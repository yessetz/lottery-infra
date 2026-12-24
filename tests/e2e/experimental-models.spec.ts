import { test, expect } from "@playwright/test";

test("six-model experiment preserves defaults, budget and frozen gap evidence", async ({
  page,
}) => {
  test.setTimeout(120000);
  await page.goto("/");
  await page.getByRole("button", { name: "Experiments", exact: true }).click();
  const experimental = page.getByRole("checkbox", {
    name: /Exponential decay/,
  });
  const gap = page.getByRole("checkbox", { name: /Regularized gap/ });
  await expect(page.getByRole("checkbox")).toHaveCount(6);
  await expect(page.getByRole("checkbox", { checked: true })).toHaveCount(4);
  await expect(experimental).not.toBeChecked();
  await expect(gap).not.toBeChecked();
  await experimental.check();
  await gap.check();
  const fixture = process.env.LOTTERY_TEST_MODE === "fixture";
  if (fixture) {
    await page.getByLabel("End date", { exact: true }).fill("2024-01-10");
    await page.getByLabel("Tickets per model per drawing").fill("2");
  }
  await page.getByRole("button", { name: "Preview experiment" }).click();
  await expect(page.locator(".preview-numbers")).toContainText(
    fixture ? "60" : "942",
    { timeout: 15000 },
  );
  const path = process.env.LOTTERY_SCREENSHOT;
  if (path) await page.locator(".experiment-form").screenshot({ path });
  if (fixture)
    await page.getByRole("button", { name: "Run experiment" }).click();
  await expect(page.locator(".comparison-table tbody tr")).toHaveCount(6, {
    timeout: 80000,
  });
  await expect(page.locator(".chart-legend svg")).toHaveCount(6);
  await expect(
    page.getByText(
      fixture
        ? "5 paired drawings · 10 tickets per model"
        : "157 paired drawings · 157 tickets per model",
    ),
  ).toBeVisible();
  await page.getByRole("button", { name: "Red", exact: true }).click();
  await page.getByRole("button", { name: "Rolling 30", exact: true }).click();
  await expect(
    page.getByRole("img", { name: /red pool rolling/ }),
  ).toBeVisible();
  if (path)
    await page
      .locator(".experiment-comparison")
      .screenshot({ path: path.replace(".png", "-comparison.png") });
  await page.getByText("Skill over time data table").click();
  await expect(page.locator(".chart-table tbody tr")).toHaveCount(
    fixture ? 5 : 157,
  );
  await page.getByRole("button", { name: "2024-01-01", exact: true }).click();
  await expect(page.locator(".prediction-card")).toHaveCount(6);
  await expect(page.locator(".ticket-evaluation")).toHaveCount(
    fixture ? 12 : 6,
  );
  const card = page
    .locator(".prediction-card")
    .filter({ hasText: "Regularized gap" });
  await card.getByText("Prediction provenance").click();
  await expect(card.getByText("Unseen in training window")).toBeVisible();
  await expect(card.getByText("gap cap", { exact: true })).toBeVisible();
  await page.setViewportSize({ width: 390, height: 844 });
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBeTruthy();
});
