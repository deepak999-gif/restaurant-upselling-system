import { render, screen, waitFor } from "@testing-library/react";
import App from "./App";

beforeEach(() => {
  global.fetch = jest.fn((url) => {
    if (String(url).includes("/menu")) {
      return Promise.resolve({
        ok: true,
        json: async () => [
          { item: "Burger", price: 120, category: "Main" },
          { item: "Pizza", price: 250, category: "Main" },
        ],
      });
    }

    return Promise.resolve({
      ok: true,
      json: async () => ({ recommended: [], free: [] }),
    });
  });
});

afterEach(() => {
  jest.resetAllMocks();
});

test("renders the scratch dining experience", async () => {
  render(<App />);

  expect(
    screen.getByRole("heading", {
      name: /turn your menu into a playful reward experience/i,
    })
  ).toBeInTheDocument();

  await waitFor(() => {
    expect(screen.getByText(/burger/i)).toBeInTheDocument();
  });

  expect(screen.getByText(/reveal your perfect add-on/i)).toBeInTheDocument();
});
