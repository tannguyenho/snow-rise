import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { WindowControls } from "../components/WindowControls";
import "../components/app.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <header className="header">
      <strong>Snow Rise</strong>
      <div className="header-drag" data-tauri-drag-region />
      <WindowControls />
    </header>
  </StrictMode>,
);
