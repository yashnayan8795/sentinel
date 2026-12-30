import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import Ajv2020 from "ajv/dist/2020";
import { describe, expect, it } from "vitest";
import type { DiagnosticResponseV1 } from "./contracts";

const schema = JSON.parse(readFileSync(resolve(process.cwd(), "../../contracts/schemas/diagnostic-response-v1.schema.json"), "utf8"));
const operationSchema = JSON.parse(readFileSync(resolve(process.cwd(), "../../contracts/schemas/operation-view-v1.schema.json"), "utf8"));
const ajv = new Ajv2020({ strict: false });

describe("shared runtime contract", () => {
  it("accepts a valid v1 runtime response", () => {
    const validate = ajv.compile<DiagnosticResponseV1>(schema);
    expect(validate({ apiVersion: "v1", status: "stubbed", summary: "contract probe" })).toBe(true);
    expect(validate({ apiVersion: "v1", status: "stubbed", summary: "x", unexpected: true })).toBe(false);
  });

  it("validates persisted operation responses against the shared API schema", () => {
    const validate = ajv.compile(operationSchema);
    expect(validate({
      operationId: "de305d54-75b4-431b-adb2-eb6b9e546014", operationType: "platform-check",
      target: "control-plane", state: "QUEUED", applicationId: "test-app", environmentId: "test-env",
      attemptCount: 0, fencingToken: 0, createdAt: "2026-01-01T00:00:00Z", updatedAt: "2026-01-01T00:00:00Z",
      resultCode: null, correlationId: "de305d54-75b4-431b-adb2-eb6b9e546014",
    })).toBe(true);
  });
});
