
import { test, expect } from '@playwright/test';

const API = process.env.API_URL || 'https://api.practicesoftwaretesting.com';

let cartId: string | undefined;

// Cleanup runs after every test, even when an assertion fails
test.afterEach(async ({ request }) => {
  if (!cartId) return;

  const deleteCartResponse = await request.delete(`${API}/carts/${cartId}`);

  expect(deleteCartResponse.status()).toBe(204);

  cartId = undefined;
});

test('creates a cart, adds a product and checks response fields', async ({ request }) => {

  // Step 1: Get a valid product dynamically
  const productsResponse = await request.get(`${API}/products`);

  expect(productsResponse.status()).toBe(200);

  const productsData = await productsResponse.json();
  const product = productsData.data[0];

  expect(product).toBeTruthy();

  // Step 2: Create a cart
  const createCartResponse = await request.post(`${API}/carts`);

  expect(createCartResponse.status()).toBe(201);

  const cart = await createCartResponse.json();

  // Store cart ID immediately for cleanup
  cartId = cart.id;

  expect(cart).toHaveProperty('id');
  expect(cart.id).toBeTruthy();

  // Step 3: Add product to the cart
  const addProductResponse = await request.post(`${API}/carts/${cartId}`, {
    data: {
      product_id: product.id,
      quantity: 1,
    },
  });

  // Debugging information
  console.log('Add product status:', addProductResponse.status());
  console.log('Add product body:', await addProductResponse.text());

  // Step 4: Check add-product response
  expect(addProductResponse.status()).toBe(200);

  // Step 5: Retrieve the cart and verify its contents
  const cartResponse = await request.get(`${API}/carts/${cartId}`);

  expect(cartResponse.status()).toBe(200);

  const updatedCart = await cartResponse.json();

  expect(updatedCart.id).toBe(cartId);
  expect(updatedCart.cart_items).toHaveLength(1);
  expect(updatedCart.cart_items[0].product_id).toBe(product.id);
  expect(updatedCart.cart_items[0].quantity).toBe(1);
});

test('returns 404 for a cart ID that does not exist', async ({ request }) => {

  // Use an ID that does not exist
  const nonExistentCartId = 'does-not-exist-123';

  const response = await request.get(`${API}/carts/${nonExistentCartId}`);

  expect(response.status()).toBe(404);
});
