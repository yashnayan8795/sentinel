import { expect, test, type Page } from "@playwright/test";

const operator = process.env.SENTINEL_E2E_OPERATOR_USERNAME ?? "phase1-operator";
const operatorPassword = process.env.SENTINEL_E2E_OPERATOR_PASSWORD;
const reader = process.env.SENTINEL_E2E_READER_USERNAME ?? "phase1-reader";
const readerPassword = process.env.SENTINEL_E2E_READER_PASSWORD;
const otherOperator = process.env.SENTINEL_E2E_OTHER_OPERATOR_USERNAME ?? "phase1-other-operator";
const otherOperatorPassword = process.env.SENTINEL_E2E_OTHER_OPERATOR_PASSWORD;
const auditor = process.env.SENTINEL_E2E_AUDITOR_USERNAME ?? "phase1-auditor";
const auditorPassword = process.env.SENTINEL_E2E_AUDITOR_PASSWORD;

async function signIn(page: Page, username: string, password: string, expectedScope = "phase1-demo:development") {
  page.on("response", response => {
    const url = new URL(response.url());
    if (url.pathname.startsWith("/api/v1/operations")) console.log(`E2E operations response: ${response.status()}`);
    if (url.pathname.includes("/protocol/openid-connect/") && response.status() >= 400)
      console.log(`E2E identity response: ${url.pathname} ${response.status()}`);
  });
  page.on("console", message => {
    if (message.type() === "error" && message.text().startsWith("SENTINEL authentication initialization failed:"))
      console.log(message.text());
  });
  await page.goto("/");
  await page.getByRole("button", { name: "Sign in" }).click();
  await page.locator("#username").fill(username);
  await page.locator("#password").fill(password);
  await page.locator("#kc-login").click();
  await expect(page.getByRole("button", { name: "Sign out" })).toBeVisible();
  const claims = await page.evaluate(() => {
    const stored = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } })
      .find(value => value.access_token)?.access_token;
    if (!stored) return { authenticated: false };
    try {
      const payload = JSON.parse(atob(stored.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))) as Record<string, unknown>;
      return { authenticated: true, issuer: payload.iss, audience: payload.aud, scopes: payload.sentinel_scopes, roles: payload.realm_access };
    } catch { return { authenticated: true, tokenClaimsReadable: false }; }
  });
  console.log(`E2E authenticated claims: ${JSON.stringify(claims)}`);
  await expect(page.getByText(expectedScope)).toBeVisible();
}

async function directSubmitStatus(page: Page, applicationId: string, environmentId: string) {
  return page.evaluate(async ({ applicationId, environmentId }) => {
    const token = Object.values(sessionStorage).map(value => {
      try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; }
    }).find(value => value.access_token)?.access_token;
    if (!token) throw new Error("No authenticated session token was available to the browser.");
    const response = await fetch("/api/v1/operations", {
      method: "POST",
      headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json", "Idempotency-Key": crypto.randomUUID() },
      body: JSON.stringify({ operationType: "platform-check", target: "control-plane", applicationId, environmentId }),
    });
    return response.status;
  }, { applicationId, environmentId });
}

async function directReadStatus(page: Page, operationId: string) {
  return page.evaluate(async id => {
    const token = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } })
      .find(value => value.access_token)?.access_token;
    const response = await fetch(`/api/v1/operations/${id}`, { headers: { Authorization: `Bearer ${token}` } });
    return response.status;
  }, operationId);
}

test("operator authenticates, queues and reads a persisted operation, with server-side scope and audit denial", async ({ page }) => {
  await signIn(page, otherOperator, otherOperatorPassword ?? "", "unassigned-app:staging");
  const diagnostic = await page.evaluate(async () => {
    const token = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } })
      .find(value => value.access_token)?.access_token;
    const response = await fetch("/api/v1/diagnostics", {
      method: "POST",
      headers: { "Authorization": `Bearer ${token}`, "Content-Type": "application/json", "X-Correlation-ID": crypto.randomUUID() },
      body: JSON.stringify({ summary: "browser-to-java-to-python-contract" }),
    });
    return { status: response.status, body: await response.json() as { apiVersion?: string; status?: string; summary?: string } };
  });
  expect(diagnostic.status).toBe(200);
  expect(diagnostic.body).toEqual({ apiVersion: "v1", status: "stubbed", summary: "browser-to-java-to-python-contract" });

  const invalidDiagnostic = await page.evaluate(async () => {
    const token = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } })
      .find(value => value.access_token)?.access_token;
    const response = await fetch("/api/v1/diagnostics", {
      method: "POST", headers: { "Authorization": `Bearer ${token}`, "Content-Type": "application/json" }, body: JSON.stringify({ summary: "" }),
    });
    return { status: response.status, body: await response.json() as { code?: string; message?: string } };
  });
  expect(invalidDiagnostic.status).toBe(400);
  expect(invalidDiagnostic.body.code).toBe("INVALID_REQUEST");
  expect(invalidDiagnostic.body.message).toBe("The request is invalid.");

  await page.getByRole("button", { name: "Queue platform check" }).click();
  await expect(page.getByRole("table")).toContainText("unassigned-app / staging");
  const outOfScopeOperationId = await page.getByTestId("operation-id").first().innerText();
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();

  await signIn(page, operator, operatorPassword ?? "");
  await page.getByRole("button", { name: "Queue platform check" }).click();
  await expect(page.getByRole("table")).toContainText("QUEUED");
  await expect(page.getByRole("table")).toContainText("phase1-demo / development");
  expect(await directSubmitStatus(page, "unassigned-app", "development")).toBe(403);
  expect(await directReadStatus(page, outOfScopeOperationId)).toBe(404);
  const restrictedAuditStatus = await page.evaluate(async () => {
    const saved = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } });
    const token = saved.find(value => value.access_token)?.access_token;
    const response = await fetch("/api/v1/audit", { headers: { Authorization: `Bearer ${token}` } });
    return response.status;
  });
  expect(restrictedAuditStatus).toBe(403);
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
});

test("reader can inspect scoped operations but cannot submit a state change", async ({ page }) => {
  await signIn(page, reader, readerPassword ?? "");
  await expect(page.getByRole("button", { name: "Queue platform check" })).toHaveCount(0);
  expect(await directSubmitStatus(page, "phase1-demo", "development")).toBe(403);
});

test("auditor can read attributable events only inside the granted scope", async ({ page }) => {
  await signIn(page, auditor, auditorPassword ?? "");
  await expect(page.getByRole("heading", { name: "Audit events" })).toBeVisible();
  await expect(page.getByRole("table").last()).toContainText("operation.submit");
  await expect(page.getByRole("table").last()).toContainText("ACCEPTED");
});

test("expired access token is rejected and the workspace returns to sign-in", async ({ page }) => {
  test.setTimeout(100_000);
  await signIn(page, reader, readerPassword ?? "");
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible({ timeout: 85_000 });
  await expect(page.getByRole("alert")).toContainText("session expired");
});

test("invalid bearer credentials are rejected by the Control Plane", async ({ page }) => {
  await page.goto("/");
  const status = await page.evaluate(async () => {
    const response = await fetch("/api/v1/operations", { headers: { Authorization: "Bearer invalid-signature-token" } });
    return response.status;
  });
  expect(status).toBe(401);
});
