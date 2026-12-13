import { Page, Locator, expect } from "@playwright/test";

export class AddQuantity {
  readonly page: Page;
  readonly quantityInput: Locator;
  readonly addToCartButton: Locator;
  readonly cartLink: Locator;
  readonly cartQuantity: Locator;

  constructor(page: Page) {
    this.page = page;
    this.quantityInput = page.locator('[data-test="quantity"]');
    this.addToCartButton = page.locator('[data-test="add-to-cart"]');
    this.cartLink = page.locator('[data-test="nav-cart"]');
    this.cartQuantity = page.locator('[data-test="product-quantity"]');
  }

  async goto() {
    await this.page.goto("https://practicesoftwaretesting.com/");
    await this.page.locator('[data-test^="product-"]').first().click();
  }

  async addQuantityToCart(quantity: number) {
    await expect(this.quantityInput).toBeVisible();
    await this.quantityInput.fill(String(quantity));
    await this.addToCartButton.click();
  }

  async openCart() {
    await this.cartLink.click();
  }
}
