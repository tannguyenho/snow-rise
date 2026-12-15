import { useEffect, useState } from "react";
import {
  closeWindow,
  isWindowMaximized,
  minimizeWindow,
  onWindowResized,
  toggleMaximizeWindow,
} from "../ipc/window";

// Khối nút – □ × ở góc phải trên cửa sổ app (FR-WIN-14). Đang phóng to thì □ là biểu tượng khôi phục.
export function WindowControls() {
  const [maximized, setMaximized] = useState(false);

  useEffect(() => {
    const sync = () => void isWindowMaximized().then(setMaximized);
    sync();
    const unlisten = onWindowResized(sync);
    return () => void unlisten.then((f) => f());
  }, []);

  return (
    <div className="window-controls">
      <button type="button" aria-label="Thu nhỏ" onClick={minimizeWindow}>–</button>
      <button type="button" aria-label={maximized ? "Khôi phục" : "Phóng to"} onClick={toggleMaximizeWindow}>
        {maximized ? "❐" : "□"}
      </button>
      <button type="button" aria-label="Đóng" onClick={closeWindow}>×</button>
    </div>
  );
}
