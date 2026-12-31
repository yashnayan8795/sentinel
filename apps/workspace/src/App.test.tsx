import { afterEach, describe, expect, it, vi } from "vitest";
import { cleanup, render, screen } from "@testing-library/react";
import { StrictMode } from "react";

const { getUser, removeUser, signIn, signOut, completeSignInCallback } = vi.hoisted(() => ({
  getUser: vi.fn(), removeUser: vi.fn(), signIn: vi.fn(), signOut: vi.fn(), completeSignInCallback: vi.fn(),
}));

vi.mock("./auth", () => ({
  identity: { getUser, removeUser, signinRedirectCallback: vi.fn() },
  signIn, completeSignInCallback,
  signOut,
}));

import { App } from "./App";

afterEach(() => { cleanup(); vi.unstubAllGlobals(); vi.clearAllMocks(); window.history.replaceState({}, "", "/"); });

const signedIn = {
  access_token: "synthetic-test-token",
  expired: false,
  profile: { sub: "synthetic-subject", preferred_username: "engineer", sentinel_scopes: ["test-app:test-env"] },
};

describe("authenticated workspace", () => {
  it("shows session-loading state until the identity lookup completes", async () => {
    let finishLookup: ((user: null) => void) | undefined;
    getUser.mockReturnValue(new Promise(resolve => { finishLookup = resolve; }));
    render(<App />);
    expect(screen.getByText("Checking your session…").getAttribute("aria-busy")).toBeNull();
    expect(screen.getByText("Checking your session…").parentElement?.getAttribute("aria-busy")).toBe("true");
    finishLookup?.(null);
    expect(await screen.findByRole("button", { name: "Sign in" })).toBeTruthy();
  });

  it("loads service and persisted operation status for the authenticated scope", async () => {
    getUser.mockResolvedValue(signedIn);
    const fetchMock = vi.fn().mockImplementation((path: string) => path.includes("operations")
      ? Promise.resolve(new Response(JSON.stringify({ items: [{
          operationId: "op-1", operationType: "platform-check", target: "control-plane", state: "SUCCEEDED",
          applicationId: "test-app", environmentId: "test-env", attemptCount: 1, fencingToken: 1,
          createdAt: "2026-01-01T00:00:00Z", updatedAt: "2026-01-01T00:00:00Z", resultCode: "CHECK_OK", correlationId: "corr-1",
        }] }), { status: 200 }))
      : Promise.resolve(new Response(JSON.stringify({ status: "UP", version: "v1" }), { status: 200 })));
    vi.stubGlobal("fetch", fetchMock);
    render(<App />);
    expect(await screen.findByText("Control plane available")).toBeTruthy();
    expect(await screen.findByText("SUCCEEDED")).toBeTruthy();
    expect(screen.getByText("test-app / test-env")).toBeTruthy();
    expect(fetchMock.mock.calls.some(call => new Headers(call[1]?.headers).get("Authorization") === "Bearer synthetic-test-token")).toBe(true);
  });

  it("handles access denial without exposing backend details", async () => {
    getUser.mockResolvedValue(signedIn);
    vi.stubGlobal("fetch", vi.fn().mockImplementation((path: string) => path.includes("operations")
      ? Promise.resolve(new Response(JSON.stringify({ code: "PRIVATE", message: "internal detail", correlationId: "corr" }), { status: 403 }))
      : Promise.resolve(new Response(JSON.stringify({ status: "UP", version: "v1" }), { status: 200 }))));
    render(<App />);
    expect((await screen.findByRole("alert")).textContent).toContain("does not have permission");
    expect(screen.queryByText("internal detail")).toBeNull();
  });

  it("offers identity-provider sign-in when no session exists", async () => {
    getUser.mockResolvedValue(null);
    render(<App />);
    expect(await screen.findByRole("button", { name: "Sign in" })).toBeTruthy();
  });

  it("shows a safe visible message when OIDC callback processing fails and clears callback parameters", async () => {
    window.history.pushState({}, "", "/auth/callback?code=synthetic-private-code&state=synthetic-state");
    completeSignInCallback.mockRejectedValue(new Error("synthetic token exchange failure"));
    render(<StrictMode><App /></StrictMode>);
    expect((await screen.findByRole("alert")).textContent).toContain("Sign-in could not be completed. Try again.");
    expect(window.location.pathname).toBe("/");
    expect(window.location.search).toBe("");
    expect(screen.queryByText("synthetic-private-code")).toBeNull();
  });
});
