import { Page, Locator } from "@playwright/test";

export class AddQuantity {
  readonly page: Page;
  readonly quantity: Locator;
  readonly increaseButton: Locator;
  readonly decreaseButton: Locator;
  readonly addToCartButton: Locator;
  readonly confirmationMessage: Locator;

  constructor(page: Page) {
    this.page = page;

    this.quantity = page.locator('[data-test="quantity"]');
    this.increaseButton = page.locator('[data-test="increase-quantity"]');
    this.decreaseButton = page.locator('[data-test="decrease-quantity"]');
    this.addToCartButton = page.locator('[data-test="add-to-cart"]');
    this.confirmationMessage = page.getByRole("alert");
  }

  async goto() {
    await this.page.goto("https://practicesoftwaretesting.com/");
    await this.page.locator('[data-test="product-name"]').first().click();
  }

  async increaseQuantity() {
    await this.increaseButton.click();
  }

  async decreaseQuantity() {
    await this.decreaseButton.click();
  }

  async addToCart() {
    await this.addToCartButton.click();
  }
}
