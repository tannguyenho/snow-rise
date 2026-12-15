const { invoke } = window.__TAURI__.core;
const win = window.__TAURI__.window.getCurrentWindow();

document.getElementById('min').onclick = () => win.minimize();
document.getElementById('max').onclick = () => win.toggleMaximize();
document.getElementById('close').onclick = () => win.close();

// Rê lên □ khoảng nửa giây thì mở Snap Layouts (Win+Z), giống nút □ thật của Windows 11.
let hoverTimer;
const max = document.getElementById('max');
max.addEventListener('mouseenter', () => { hoverTimer = setTimeout(() => invoke('snap_layout'), 500); });
max.addEventListener('mouseleave', () => clearTimeout(hoverTimer));
max.addEventListener('mousedown', () => clearTimeout(hoverTimer));

// Chuột phải vùng header: menu hệ thống của Windows.
document.querySelector('[data-tauri-drag-region]').addEventListener('contextmenu', (e) => {
  e.preventDefault();
  invoke('system_menu');
});
