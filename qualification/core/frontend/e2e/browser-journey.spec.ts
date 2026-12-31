import { test, expect } from "@playwright/test";

test("real browser completes React to Java to Python and reports bounded failures", async ({ page }) => {
  const browserErrors: string[] = [];
  page.on("pageerror", (error) => browserErrors.push(error.name));

  const bridgeResponse = page.waitForResponse((response) => response.url().endsWith("/api/v1/bridge"));
  await page.goto("/", { waitUntil: "commit" });
  await bridgeResponse;
  await expect(page.getByRole("status")).toContainText("Browser → Java → Python responded: UP");
  expect(browserErrors).toEqual([]);

  const bridge = async (summary: string) => page.evaluate(async (value) => {
    const response = await fetch("/api/v1/bridge", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ summary: value }),
    });
    return { status: response.status, body: await response.text() };
  }, summary);

  const malformed = await bridge("__e2e_malformed__");
  expect(malformed.status).toBe(502);
  expect(malformed.body).toContain('"status":502');
  expect(malformed.body).not.toContain("synthetic downstream");

  const unavailable = await bridge("__e2e_unavailable__");
  expect(unavailable.status).toBe(503);
  expect(unavailable.body).toContain('"status":503');
  expect(unavailable.body).not.toContain("synthetic downstream");

  const timeout = await bridge("__e2e_timeout__");
  expect(timeout.status).toBe(504);
  expect(timeout.body).toContain('"status":504');
  expect(timeout.body).not.toContain("synthetic downstream");
});
