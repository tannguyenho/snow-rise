import { getCurrentWindow } from "@tauri-apps/api/window";

// Điều khiển cửa sổ hiện tại cho khối nút – □ × tự vẽ (WIN-12).
const win = () => getCurrentWindow();

export const minimizeWindow = () => win().minimize();
export const toggleMaximizeWindow = () => win().toggleMaximize();
export const closeWindow = () => win().close();
export const isWindowMaximized = () => win().isMaximized();
export const onWindowResized = (handler: () => void) => win().onResized(handler);
