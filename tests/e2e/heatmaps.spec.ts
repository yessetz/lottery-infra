import { test, expect } from "@playwright/test";

test("Explore stored positions, periods, pairs, gaps and deviations", async ({
  page,
}) => {
  test.setTimeout(120_000);
  page.setDefaultTimeout(15_000);
  const select = (name: string) =>
    page.getByRole("combobox", { name, exact: true });
  const button = (name: string) =>
    page.getByRole("button", { name, exact: true });
  const matrix = page.getByRole("group", { name: "Interactive heat map" });
  await page.goto("/");
  await expect(page.getByRole("region", { name: "White balls" })).toBeVisible({
    timeout: 30000,
  });
  if (process.env.LOTTERY_TEST_MODE === "live") {
    await page.getByLabel("Start date").fill("2024-01-01");
    await page.getByLabel("End date").fill("2024-12-31");
    await button("Apply filters").click();
  }
  await button("Positions").click();
  await expect(matrix.getByRole("button")).toHaveCount(345, { timeout: 30000 });
  const third = matrix.locator('[data-map-cell="2-30"]');
  await third.focus();
  const inspector = page.getByRole("status", { name: "Selected cell" });
  await expect(inspector).toContainText("Third, White 31");
  await expect(inspector).toContainText("Fair 2.72%");
  await page.keyboard.press("ArrowRight");
  await expect(inspector).toContainText("Third, White 32");
  await page.keyboard.press("ArrowLeft");
  const shots = process.env.LOTTERY_SCREENSHOT;
  await page.mouse.move(1, 1);
  if (shots) await page.locator(".heat-panel").screenshot({ path: shots });
  await select("Position").selectOption("3");
  await expect(matrix.getByRole("button")).toHaveCount(69);
  await select("Cell value").selectOption("difference");
  await page.getByText("Heat map data table").click();
  await expect(
    page
      .getByRole("table", { name: /Values for the displayed/ })
      .getByRole("row"),
  ).toHaveCount(70);
  await button("Temporal").click();
  await select("Group by").selectOption("year");
  await select("Pool").selectOption("red");
  await expect(matrix.getByRole("button")).toHaveCount(26, { timeout: 15000 });
  await button("Pairs").click();
  await button("Next rows").click({ timeout: 15000 });
  await expect(inspector).toContainText("White 13");
  await select("Pool").selectOption("white_red");
  await select("Pair with").selectOption("9", { timeout: 15000 });
  await matrix.locator('[data-map-cell="0-8"]').click();
  await expect(inspector).toContainText("White 9, Powerball 9");
  await button("Recurrence").click();
  await expect(inspector).toContainText("Current gap", { timeout: 15000 });
  await button("Deviation").click();
  await expect(inspector).toContainText("Standardized", { timeout: 15000 });
  await page.setViewportSize({ width: 390, height: 844 });
  await expect(matrix).toBeVisible();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= window.innerWidth,
    ),
  ).toBeTruthy();
  if (shots)
    await page
      .locator(".heat-panel")
      .screenshot({ path: shots.replace(".png", "-mobile.png") });
  await button("Frequency").click();
  await expect(page.getByRole("region", { name: "White balls" })).toBeVisible({
    timeout: 15000,
  });
});
