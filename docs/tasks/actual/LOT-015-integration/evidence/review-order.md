# M0–M1 review order

All repositories are owned by yessetz. Review and merge task groups in ascending plan dependency order. Every PR targets its same-repository dependency or the eventual `main` base. Retarget stacked PRs after each dependency merges. The listed SHA is the implementation head observed before final administrative documentation updates.

| Task | Repository | Branch | Implementation SHA | Base | PR |
|---|---|---|---|---|---|
| LOT-001 | lottery-infra | `docs/LOT-001-governance` | `db6f3b9adef8802775fbf1811e00bcfeea199945` | `main` | [#1](https://github.com/yessetz/lottery-infra/pull/1) |
| LOT-001 | lottery-api | `docs/LOT-001-governance` | `18c4ceab88580d01acc3af391b44ee4329961b5f` | `main` | [#1](https://github.com/yessetz/lottery-api/pull/1) |
| LOT-001 | lottery-analysis | `docs/LOT-001-governance` | `43df91c622a19ff75f0984f4bcf4679e34543a7b` | `main` | [#1](https://github.com/yessetz/lottery-analysis/pull/1) |
| LOT-001 | lottery-web | `docs/LOT-001-governance` | `c06fd2d7721fa41f8cdc9cce6fc3adb31201033c` | `main` | [#1](https://github.com/yessetz/lottery-web/pull/1) |
| LOT-002 | lottery-infra | `feat/LOT-002-scaffold-ci` | `6dbb404e7b411f8294f7950c8b1212a549f72619` | `docs/LOT-001-governance` | [#2](https://github.com/yessetz/lottery-infra/pull/2) |
| LOT-002 | lottery-api | `feat/LOT-002-scaffold-ci` | `806e582f11cbdb5fe8a7ef846338daa8e46d2969` | `docs/LOT-001-governance` | [#2](https://github.com/yessetz/lottery-api/pull/2) |
| LOT-002 | lottery-analysis | `feat/LOT-002-scaffold-ci` | `644603742ccc062d38b75ae69002c16f339c00b3` | `docs/LOT-001-governance` | [#2](https://github.com/yessetz/lottery-analysis/pull/2) |
| LOT-002 | lottery-web | `feat/LOT-002-scaffold-ci` | `859f0b00c3c73a1f251706f40e38628fed259983` | `docs/LOT-001-governance` | [#2](https://github.com/yessetz/lottery-web/pull/2) |
| LOT-003 | lottery-infra | `feat/LOT-003-compose` | `6cc958683cb1ba2193bb4a1a8681ea5772aa6a93` | `feat/LOT-002-scaffold-ci` | [#3](https://github.com/yessetz/lottery-infra/pull/3) |
| LOT-010 | lottery-api | `feat/LOT-010-rules-schema` | `3936da162b2cf1ac7e6de71518508ed7c0a2fcd3` | `feat/LOT-002-scaffold-ci` | [#3](https://github.com/yessetz/lottery-api/pull/3) |
| LOT-011 | lottery-api | `feat/LOT-011-history-sync` | `d45897f66ca82f9be84a1e61640cb6a63b315363` | `feat/LOT-010-rules-schema` | [#4](https://github.com/yessetz/lottery-api/pull/4) |
| LOT-012 | lottery-api | `feat/LOT-012-draws-api` | `5db3c14a839c630d1b86f0a983089bcf85573457` | `feat/LOT-011-history-sync` | [#5](https://github.com/yessetz/lottery-api/pull/5) |
| LOT-013 | lottery-api | `feat/LOT-013-frequency-analysis` | `8e7249b2291978456af1fe79ae6131ba47490f91` | `feat/LOT-012-draws-api` | [#6](https://github.com/yessetz/lottery-api/pull/6) |
| LOT-013 | lottery-analysis | `feat/LOT-013-frequency-analysis` | `6717f1611d833c8da58b4f87b6c8edaa67ce4305` | `feat/LOT-002-scaffold-ci` | [#3](https://github.com/yessetz/lottery-analysis/pull/3) |
| LOT-014 | lottery-web | `feat/LOT-014-dashboard` | `a57cc9d30972958b311957a24d6ffa8ac0fa569c` | `feat/LOT-002-scaffold-ci` | [#3](https://github.com/yessetz/lottery-web/pull/3) |
| LOT-015 | lottery-infra | `feat/LOT-015-integration` | `8bc1c7f21664c8c3a5d8a697e11051776e3b066c` | `feat/LOT-003-compose` | [#4](https://github.com/yessetz/lottery-infra/pull/4) |
