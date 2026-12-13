import { test, expect } from "@playwright/test";
import { AddQuantity } from "../src/Pages/quantity";

test("shopper can increase product quantity", async ({ page }) => {
  const addQuantity = new AddQuantity(page);

  await addQuantity.goto();
  await addQuantity.addQuantityToCart(2);
  await addQuantity.openCart();

  await expect(addQuantity.cartQuantity).toHaveValue("2");
});
