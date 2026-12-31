import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api": process.env.SENTINEL_CONTROL_PLANE_URL ?? "http://127.0.0.1:8080",
      "/actuator": process.env.SENTINEL_CONTROL_PLANE_URL ?? "http://127.0.0.1:8080",
    },
  },
});
