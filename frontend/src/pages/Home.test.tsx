import { describe, test, expect } from "vitest";
import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import Home from "./Home";

function renderHome() {
  return render(
    <MemoryRouter>
      <Home />
    </MemoryRouter>
  );
}

describe("Home page", () => {
  test("shows main heading", () => {
    renderHome();

    expect(
      screen.getByRole("heading", { level: 1 })
    ).toHaveTextContent(/Дневник настроения/i);
  });

  test("shows diary navigation", () => {
    renderHome();

    expect(
      screen.getByRole("link", { name: "Создать запись" })
    ).toHaveAttribute("href", "/entries/new");

    expect(
      screen.getByRole("link", { name: "Мои записи" })
    ).toHaveAttribute("href", "/entries");
  });

  test("shows support and meeting navigation", () => {
    renderHome();

    expect(
      screen.getByRole("link", { name: "Комнаты поддержки" })
    ).toHaveAttribute("href", "/rooms");

    expect(
      screen.getByRole("link", { name: "Встречи" })
    ).toHaveAttribute("href", "/meetings");
  });
});
