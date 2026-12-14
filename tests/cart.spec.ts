import { test, expect } from "@playwright/test";

const API = "https://api.practicesoftwaretesting.com";

test.describe("Carts API", () => {

  let cartId: string | undefined;

  test.afterEach(async ({ request }) => {
    if (cartId) {
      const response = await request.delete(`${API}/carts/${cartId}`);
      expect(response.status()).toBe(204);
      cartId = undefined;
    }
  });

  test("create a cart and add a product", async ({ request }) => {
  
    const productsResponse = await request.get(`${API}/products`);
    expect(productsResponse.status()).toBe(200);
    const product = (await productsResponse.json()).data[0];

    const createResponse = await request.post(`${API}/carts`);
    expect(createResponse.status()).toBe(201);
    cartId = (await createResponse.json()).id;
    expect(cartId).toBeTruthy();


    const addResponse = await request.post(`${API}/carts/${cartId}`, {
      data: { product_id: product.id, quantity: 2 },
    });
    expect(addResponse.status()).toBe(200);

    
    const cartResponse = await request.get(`${API}/carts/${cartId}`);
    expect(cartResponse.status()).toBe(200);
    const cart = await cartResponse.json();
    expect(cart.id).toBe(cartId);
    expect(cart.cart_items).toHaveLength(1);
    expect(cart.cart_items[0].product_id).toBe(product.id);
    expect(cart.cart_items[0].quantity).toBe(2);
  });

  test("a cart id that does not exist returns 404", async ({ request }) => {
    
    const response = await request.get(`${API}/carts/does-not-exist-123`);

    expect(response.status()).toBe(404);
    expect(await response.json()).toEqual({ message: "Requested item not found" });
  });
});