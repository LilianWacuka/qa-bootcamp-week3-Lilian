import { test, expect } from "@playwright/test";

test("search for pliers returns only products with pliers in the name", async ({
  page,
}) => {
  await page.goto("https://practicesoftwaretesting.com/");

  await page.getByRole("textbox").fill("pliers");

  const searchResponse = page.waitForResponse((res) =>
    res.url().includes("/products/search"),
  );

  await page.getByRole("button", { name: "Search" }).click();
  await searchResponse;

  const productNames = page.locator('[data-test="product-name"]');

  await expect(productNames.first()).toBeVisible();

  const names = await productNames.allTextContents();
  for (const name of names) {
    expect(name.toLowerCase()).toContain("pliers");
  }
});
