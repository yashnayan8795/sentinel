// @vitest-environment jsdom
import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { App } from "./ui";

afterEach(() => {
  cleanup();
  vi.unstubAllGlobals();
});

describe("M0.3 frontend health journey", () => {
  it("shows loading while the API request is pending", () => {
    vi.stubGlobal("fetch", vi.fn(() => new Promise<Response>(() => undefined)));
    render(<App />);
    expect(screen.getByRole("status").textContent).toContain("Loading");
  });

  it("shows a typed success response", async () => {
    vi.stubGlobal("fetch", vi.fn()
      .mockResolvedValueOnce({ ok: true, json: async () => ({ status: "UP" }) })
      .mockResolvedValueOnce({ ok: true, json: async () => ({
        status: "stubbed", summary: "synthetic browser integration check",
      }) }));
    render(<App />);
    expect(await screen.findByText("Browser → Java → Python responded: UP")).toBeTruthy();
    expect(fetch).toHaveBeenCalledTimes(2);
  });

  it("shows a generic error for an invalid response contract", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue({
      ok: true,
      json: async () => ({ status: 42 }),
    }));
    render(<App />);
    expect((await screen.findByRole("alert")).textContent).toContain(
      "Qualification API is unavailable or returned an invalid response.",
    );
  });

  it("shows a generic error when the API is unavailable", async () => {
    vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new TypeError("offline")));
    render(<App />);
    expect((await screen.findByRole("alert")).textContent).toContain(
      "Qualification API is unavailable or returned an invalid response.",
    );
  });

  it("shows a generic error for an invalid bridge response", async () => {
    vi.stubGlobal("fetch", vi.fn()
      .mockResolvedValueOnce({ ok: true, json: async () => ({ status: "UP" }) })
      .mockResolvedValueOnce({ ok: true, json: async () => ({ status: "stubbed", summary: "wrong" }) }));
    render(<App />);
    expect((await screen.findByRole("alert")).textContent).toContain(
      "Qualification API is unavailable or returned an invalid response.",
    );
  });
});
