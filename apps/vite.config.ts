import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Ba trang riêng cho ba cửa sổ, để bundle của widget và Thêm việc nhanh nhỏ (PERF-04, PERF-05).
export default defineConfig({
  plugins: [react()],
  clearScreen: false,
  server: { port: 1420, strictPort: true },
  build: {
    target: "chrome120",
    rollupOptions: {
      input: { main: "main.html", widget: "widget.html", "quick-add": "quick-add.html" },
    },
  },
});
