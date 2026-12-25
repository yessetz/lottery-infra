"""A disposable Compose project, with no running scheduler or shared test volumes."""

from contextlib import contextmanager
import os
from pathlib import Path
import secrets
import socket
import subprocess
import tempfile

from run import build_environment, root


class Project:
    def __init__(self, directory, real, long_fixture):
        self.real = real
        self.mode = "live" if real else "fixture"
        project = f"lottery-research-{secrets.token_hex(6)}"
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        self.url = f"http://localhost:{port}"
        config = directory / "project.env"
        config.write_text(
            f"POSTGRES_PASSWORD={secrets.token_hex(24)}\nWORKER_TOKEN={secrets.token_hex(32)}\nDATA_MODE={self.mode}\nWEB_PORT={port}\n"
        )
        config.chmod(0o600)
        self.env = (
            os.environ
            | build_environment()
            | dict(
                DATA_MODE=self.mode,
                WEB_PORT=str(port),
                FIXTURE_NOW="2024-01-11T12:00:00Z"
                if long_fixture
                else "2026-12-17T12:00:00Z",
                FIXTURE_HISTORY_START="2021-08-23" if long_fixture else "2026-12-12",
                FIXTURE_SCENARIO="initial" if long_fixture else "gap",
            )
        )
        self.base = ["docker", "compose", "-p", project, "--env-file", str(config)]

    def compose(self, *args, capture=False, **overrides):
        result = subprocess.run(
            [*self.base, *args],
            cwd=root,
            check=True,
            text=True,
            env=self.env | overrides,
            stdout=subprocess.PIPE if capture else None,
        )
        return result.stdout

    def sql(self, statement):
        return self.compose(
            "exec",
            "-T",
            "db",
            "psql",
            "-X",
            "-v",
            "ON_ERROR_STOP=1",
            "-U",
            "lottery",
            "-d",
            "lottery",
            "-Atc",
            statement,
            capture=True,
        ).strip()

    def counts(self):
        return self.sql("""SELECT (SELECT count(*) FROM expected_draws),(SELECT count(*) FROM draw_revisions),
              (SELECT count(*) FROM source_attempts),(SELECT count(*) FROM import_runs),(SELECT count(*) FROM result_events)""")

    def backup(self, path, *, live=False):
        base = (
            [
                "docker",
                "compose",
                "-p",
                "lottery-live",
                "--env-file",
                str(root / ".env.live"),
            ]
            if live
            else self.base
        )
        with path.open("xb") as file:
            path.chmod(0o600)
            subprocess.run(
                [
                    *base,
                    "exec",
                    "-T",
                    "db",
                    "pg_dump",
                    "-Fc",
                    "-U",
                    "lottery",
                    "-d",
                    "lottery",
                ],
                cwd=root,
                check=True,
                stdout=file,
                env=None if live else self.env,
            )

    def restore_archive(self, directory):
        self.compose("up", "-d", "--wait", "db")
        archive = directory / "archive.dump"
        self.backup(archive, live=True)
        with archive.open("rb") as file:
            subprocess.run(
                [
                    *self.base,
                    "exec",
                    "-T",
                    "db",
                    "pg_restore",
                    "--exit-on-error",
                    "--no-owner",
                    "--no-privileges",
                    "-U",
                    "lottery",
                    "-d",
                    "lottery",
                ],
                cwd=root,
                env=self.env,
                check=True,
                stdin=file,
            )

    def fixture_sync(self, *args, **overrides):
        assert not self.real
        self.compose("run", "--build", "--rm", "--no-deps", "sync", *args, **overrides)


@contextmanager
def isolated(real, *, long_fixture=False):
    with tempfile.TemporaryDirectory(prefix="lottery-research-") as temp:
        path = Path(temp)
        project = Project(path, real, long_fixture)
        try:
            if real:
                project.restore_archive(path)
            project.compose(
                "up", "-d", "--build", "--wait", "db", "api", "analysis", "web"
            )
            if not real:
                project.fixture_sync()
            yield project
        except Exception:
            project.compose("logs", "--tail", "40", "api", "analysis")
            raise
        finally:
            project.compose("down", "--volumes", "--remove-orphans")
