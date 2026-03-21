import { render, screen, waitFor } from "@testing-library/react";
import App from "./App";

beforeEach(() => {
  global.fetch = jest.fn((url) => {
    if (String(url).includes("/menu")) {
      return Promise.resolve({
        ok: true,
        json: async () => [
          { item: "Masala Dosa", price: 200, section: "South Indian", role: "south_indian_main", cuisine: "south_indian" },
          { item: "Paneer Butter Masala", price: 340, section: "Indian Main Course", role: "main_curry", cuisine: "indian" },
        ],
      });
    }

    if (String(url).includes("/recommend")) {
      return Promise.resolve({
        ok: true,
        json: async () => ({
          basket: {
            selected_count: 1,
            selected_total: 200,
            sections: ["South Indian"],
            cuisines: ["south_indian"],
          },
          recommendations: [
            {
              addon: "Plain Idli (2 pcs)",
              addon_price: 170,
              free_item: "Extra Coconut Chutney",
              free_item_est_cost: 10,
              gross_margin_value: 120,
              estimated_profit_after_free: 110,
              strategy_tag: "Cuisine-matched add-on",
              reason: "A South Indian side adds variety while staying consistent with the chosen cuisine.",
            },
          ],
        }),
      });
    }

    return Promise.resolve({
      ok: true,
      json: async () => ({}),
    });
  });
});

afterEach(() => {
  jest.resetAllMocks();
});

test("renders the restaurant offer engine", async () => {
  render(<App />);

  expect(
    screen.getByRole("heading", {
      name: /pick your dishes and scratch to unlock a special recommendation/i,
    })
  ).toBeInTheDocument();

  await waitFor(() => {
    expect(screen.getAllByText(/south indian/i).length).toBeGreaterThan(0);
  });

  expect(screen.getByText(/choose your dishes with a sideways swipe/i)).toBeInTheDocument();
});
