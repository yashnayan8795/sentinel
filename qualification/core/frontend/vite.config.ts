import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/actuator": process.env.QUALIFICATION_API_TARGET ?? "http://127.0.0.1:18080",
      "/api": process.env.QUALIFICATION_API_TARGET ?? "http://127.0.0.1:18080",
    },
  },
});
