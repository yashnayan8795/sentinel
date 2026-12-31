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
  const tokenResponses: Array<{ status: number; error?: string }> = [];
  page.on("response", response => {
    const url = new URL(response.url());
    if (url.pathname.startsWith("/api/v1/operations")) console.log(`E2E operations response: ${response.status()}`);
    if (url.pathname.endsWith("/protocol/openid-connect/token")) {
      void response.json().catch(() => ({})).then((body: { error?: string }) => {
        const allowed = new Set(["invalid_grant", "invalid_request", "unauthorized_client", "invalid_scope", "invalid_client"]);
        tokenResponses.push({ status: response.status(), ...(allowed.has(body.error ?? "") ? { error: body.error } : {}) });
      });
    }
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
  expect(new URL(page.url()).pathname).toBe("/");
  expect(new URL(page.url()).search).toBe("");
  await expect.poll(() => tokenResponses.length).toBe(1);
  console.log(`E2E OIDC code exchange: ${JSON.stringify(tokenResponses)}`);
  expect(tokenResponses).toEqual([{ status: 200 }]);
  const claims = await page.evaluate(() => {
    const stored = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } })
      .find(value => value.access_token)?.access_token;
    if (!stored) return { authenticated: false };
    try {
      const payload = JSON.parse(atob(stored.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))) as Record<string, unknown>;
      const audience = Array.isArray(payload.aud) ? payload.aud : [payload.aud];
      return { authenticated: true, issuer: payload.iss, audience, scopes: payload.sentinel_scopes, roles: payload.realm_access };
    } catch { return { authenticated: true, tokenClaimsReadable: false }; }
  });
  console.log(`E2E authenticated claim summary: ${JSON.stringify(claims)}`);
  expect(claims).toMatchObject({ authenticated: true, issuer: "http://127.0.0.1:8180/realms/sentinel", audience: expect.arrayContaining(["sentinel-control-plane"]), scopes: [expectedScope] });
  expect((claims.roles as { roles?: string[] } | undefined)?.roles).toEqual(expect.arrayContaining([username.includes("auditor") ? "sentinel-auditor" : username.includes("reader") ? "sentinel-reader" : "sentinel-operator"]));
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

async function queueAndWaitForSubmittedOperation(page: Page): Promise<string> {
  const submittedResponsePromise = page.waitForResponse(response => {
    const url = new URL(response.url());
    return url.pathname === "/api/v1/operations" && response.request().method() === "POST";
  });
  await page.getByRole("button", { name: "Queue platform check" }).click();
  const submittedResponse = await submittedResponsePromise;
  expect(submittedResponse.status()).toBe(202);
  const submittedBody = await submittedResponse.json() as { operationId?: string };
  expect(submittedBody.operationId).toMatch(/^[0-9a-f-]{36}$/i);
  const submittedOperationId = submittedBody.operationId!;

  const submittedIdCell = page.getByTestId("operation-id").filter({ hasText: submittedOperationId });
  await expect(submittedIdCell).toHaveText(submittedOperationId);
  const submittedRow = submittedIdCell.locator("xpath=ancestor::tr");
  await expect(submittedRow.getByTestId("operation-id")).toHaveText(submittedOperationId);
  await expect.poll(() => submittedRow.locator("td").nth(3).innerText(), { timeout: 20_000 }).toBe("SUCCEEDED");
  return submittedOperationId;
}

test("operator authenticates, queues and reads a persisted operation, with server-side scope and audit denial", async ({ page }) => {
  await signIn(page, otherOperator, otherOperatorPassword ?? "", "unassigned-app:staging");
  await expect(page.getByTestId("qualification-plan-fixture")).toHaveCount(0);
  await page.goto("/qualification/index.html");
  await expect(page.getByRole("alert")).toContainText("authenticated auditor session is required");
  await page.goto("/");
  await expect(page.getByRole("button", { name: "Queue platform check" })).toBeVisible();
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

  await queueAndWaitForSubmittedOperation(page);
  await expect(page.getByRole("table")).toContainText("unassigned-app / staging");
  const outOfScopeOperationId = await page.getByTestId("operation-id").first().innerText();
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();

  await signIn(page, operator, operatorPassword ?? "");
  await queueAndWaitForSubmittedOperation(page);
  await expect(page.getByRole("table")).toContainText("phase1-demo / development");
  await expect(page.getByRole("table")).not.toContainText("unassigned-app / staging");
  expect(await directSubmitStatus(page, "unassigned-app", "development")).toBe(403);
  expect(await directSubmitStatus(page, "phase1-demo", "staging")).toBe(403);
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
  const token = await page.evaluate(() => Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } }).find(value => value.access_token)?.access_token);
  expect(token).toBeTruthy();
  const scopeEdit = await page.request.post("http://127.0.0.1:8180/realms/sentinel/account", {
    headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" },
    data: { attributes: { sentinel_scopes: ["unassigned-app:staging"] } },
  });
  expect([400, 403]).toContain(scopeEdit.status());
});

test("auditor can read attributable events only inside the granted scope", async ({ page }) => {
  await signIn(page, otherOperator, otherOperatorPassword ?? "", "unassigned-app:staging");
  await queueAndWaitForSubmittedOperation(page);
  const outOfScopeId = await page.getByTestId("operation-id").first().innerText();
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
  await signIn(page, operator, operatorPassword ?? "");
  await queueAndWaitForSubmittedOperation(page);
  await page.getByRole("button", { name: "Sign out" }).click();
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
  await signIn(page, auditor, auditorPassword ?? "");
  expect(await directReadStatus(page, outOfScopeId)).toBe(403);
  await expect(page.getByRole("heading", { name: "Audit events" })).toBeVisible();
  await expect(page.getByRole("table").last()).toContainText("operation.submit");
  await expect(page.getByRole("table").last()).toContainText("ACCEPTED");
  await expect(page.getByTestId("qualification-plan-fixture")).toHaveCount(0);
  await page.goto("/qualification/index.html");
  const fixture = page.getByTestId("qualification-plan-fixture");
  await expect(fixture).toBeVisible();
  const revisionBefore = await fixture.getByTestId("plan-revision").innerText();
  await fixture.getByRole("button", { name: "Approve fixture revision" }).click();
  await expect(fixture.getByRole("status")).toContainText(`APPROVED for ${revisionBefore}`);
  await fixture.getByRole("textbox", { name: "Plan summary" }).fill("Changed synthetic limits require new review.");
  await expect(fixture.getByTestId("plan-revision")).not.toHaveText(revisionBefore);
  await expect(fixture.getByRole("status")).toHaveCount(0);
  await expect(fixture).toContainText("a new grant would be required");
});

test("expired access token is rejected and the workspace returns to sign-in", async ({ page }) => {
  test.setTimeout(100_000);
  await signIn(page, reader, readerPassword ?? "");
  const oldToken = await page.evaluate(() => Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } }).find(value => value.access_token)?.access_token);
  expect(oldToken).toBeTruthy();
  const exp = await page.evaluate(token => Number(JSON.parse(atob(token!.split(".")[1].replace(/-/g, "+").replace(/_/g, "/"))).exp), oldToken);
  await expect(page.getByRole("alert")).toContainText("session expired", { timeout: Math.max(10_000, exp * 1000 - Date.now() + 8_000) });
  await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
  await page.waitForTimeout(Math.max(0, exp * 1000 + 6_000 - Date.now()));
  const status = await page.evaluate(async token => (await fetch("/api/v1/operations", { headers: { Authorization: `Bearer ${token}` } })).status, oldToken);
  expect(status).toBe(401);
});

test("invalid bearer credentials are rejected by the Control Plane", async ({ page }) => {
  await page.goto("/");
  const status = await page.evaluate(async () => {
    const response = await fetch("/api/v1/operations", { headers: { Authorization: "Bearer invalid-signature-token" } });
    return response.status;
  });
  expect(status).toBe(401);
});

test("invalid identity credentials produce a visible safe failure", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("button", { name: "Sign in" }).click();
  await page.locator("#username").fill(operator);
  await page.locator("#password").fill("intentionally-invalid-credential");
  await page.locator("#kc-login").click();
  await expect(page.locator("body")).toContainText(/invalid|incorrect|failed/i);
});

test("real downstream timeout and unavailability return bounded gateway errors", async ({ page }) => {
  test.setTimeout(30_000);
  const pythonPid = Number(process.env.SENTINEL_PYTHON_PID);
  expect(Number.isInteger(pythonPid) && pythonPid > 0).toBe(true);
  await signIn(page, operator, operatorPassword ?? "");
  process.kill(-pythonPid, "SIGSTOP");
  try {
    const timed = await page.evaluate(async () => {
      const token = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } }).find(value => value.access_token)?.access_token;
      const started = performance.now();
      const response = await fetch("/api/v1/diagnostics", { method: "POST", headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" }, body: JSON.stringify({ summary: "bounded-timeout-check" }) });
      return { status: response.status, elapsedMs: performance.now() - started };
    });
    expect(timed.status).toBe(504);
    expect(timed.elapsedMs).toBeLessThan(6_000);
  } finally {
    process.kill(-pythonPid, "SIGCONT");
  }
  const token = await page.evaluate(() => Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } }).find(value => value.access_token)?.access_token);
  await expect.poll(async () => page.evaluate(async accessToken => (await fetch("/api/v1/runtime/ready", { headers: { Authorization: `Bearer ${accessToken}` } })).status, token), { timeout: 10_000 }).toBe(200);
  process.kill(-pythonPid, "SIGTERM");
  await expect.poll(async () => page.evaluate(async accessToken => (await fetch("/api/v1/runtime/ready", { headers: { Authorization: `Bearer ${accessToken}` } })).status, token), { timeout: 10_000 }).toBe(503);
  const unavailable = await page.evaluate(async () => {
    const token = Object.values(sessionStorage).map(value => { try { return JSON.parse(value) as { access_token?: string }; } catch { return {}; } }).find(value => value.access_token)?.access_token;
    const response = await fetch("/api/v1/diagnostics", { method: "POST", headers: { Authorization: `Bearer ${token}`, "Content-Type": "application/json" }, body: JSON.stringify({ summary: "downstream-unavailable-check" }) });
    return response.status;
  });
  expect(unavailable).toBe(503);
});
