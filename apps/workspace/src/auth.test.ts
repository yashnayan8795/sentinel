import { afterEach, describe, expect, it, vi } from "vitest";

const { callbackExchange } = vi.hoisted(() => ({ callbackExchange: vi.fn() }));

vi.mock("oidc-client-ts", () => ({
  UserManager: class {
    signinRedirectCallback = callbackExchange;
    getUser = vi.fn();
    signinRedirect = vi.fn();
    signoutRedirect = vi.fn();
    removeUser = vi.fn();
  },
  WebStorageStateStore: class { constructor(_settings: unknown) {} },
}));

import { completeSignInCallback, singleFlight } from "./auth";

afterEach(() => {
  callbackExchange.mockReset();
  window.history.replaceState({}, "", "/");
});

describe("OIDC callback coordination", () => {
  it("shares one pending callback exchange between concurrent StrictMode consumers and clears the URL", async () => {
    window.history.pushState({}, "", "/auth/callback?code=synthetic-code&state=synthetic-state");
    const user = { access_token: "synthetic-token", expired: false };
    callbackExchange.mockResolvedValue(user);

    const first = completeSignInCallback();
    const second = completeSignInCallback();

    expect(first).toBe(second);
    await expect(first).resolves.toBe(user);
    expect(callbackExchange).toHaveBeenCalledTimes(1);
    expect(window.location.pathname).toBe("/");
    expect(window.location.search).toBe("");
  });

  it("shares a rejected callback promise without repeating the authorization-code exchange", async () => {
    const exchange = vi.fn().mockRejectedValue(new Error("synthetic invalid grant"));
    const run = singleFlight(exchange);
    const first = run();
    const second = run();
    expect(first).toBe(second);
    await expect(first).rejects.toThrow("synthetic invalid grant");
    expect(exchange).toHaveBeenCalledTimes(1);
  });
});
