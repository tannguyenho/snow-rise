// Spike #119: khay, single instance, chạy nền, cửa sổ không thanh tiêu đề.
// Dùng xong bỏ, không merge.
#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use std::io::Write;
use tauri::{
    menu::{Menu, MenuItem, PredefinedMenuItem},
    tray::{MouseButton, MouseButtonState, TrayIconBuilder, TrayIconEvent},
    AppHandle, Manager, WindowEvent,
};

fn log(msg: &str) {
    let path = std::env::temp_dir().join("spike-khay.log");
    if let Ok(mut f) = std::fs::OpenOptions::new().create(true).append(true).open(path) {
        let _ = writeln!(f, "{:?} pid={} {}", std::time::SystemTime::now(), std::process::id(), msg);
    }
}

fn show_main(app: &AppHandle) {
    if let Some(w) = app.get_webview_window("main") {
        let _ = w.unminimize();
        let _ = w.show();
        let _ = w.set_focus();
    }
}

/// Mở bảng Snap Layouts bằng Win+Z (Windows 11). Cửa sổ không viền không có
/// nút □ thật nên Windows không tự hiện bảng khi rê chuột.
#[tauri::command]
fn snap_layout(window: tauri::WebviewWindow) {
    log("snap_layout");
    let _ = window.set_focus();
    #[cfg(windows)]
    unsafe {
        use windows_sys::Win32::UI::Input::KeyboardAndMouse::*;
        let key = |vk: u16, up: bool| INPUT {
            r#type: INPUT_KEYBOARD,
            Anonymous: INPUT_0 {
                ki: KEYBDINPUT {
                    wVk: vk,
                    wScan: 0,
                    dwFlags: if up { KEYEVENTF_KEYUP } else { 0 },
                    time: 0,
                    dwExtraInfo: 0,
                },
            },
        };
        let inputs = [key(VK_LWIN, false), key(b'Z' as u16, false), key(b'Z' as u16, true), key(VK_LWIN, true)];
        SendInput(inputs.len() as u32, inputs.as_ptr(), std::mem::size_of::<INPUT>() as i32);
    }
}

/// Mở menu hệ thống (Khôi phục, Di chuyển, Kích thước, Thu nhỏ, Phóng to, Đóng)
/// tại vị trí con trỏ, như chuột phải lên thanh tiêu đề thật.
#[tauri::command]
fn system_menu(window: tauri::WebviewWindow) {
    log("system_menu");
    #[cfg(windows)]
    unsafe {
        use windows_sys::Win32::Foundation::{LPARAM, POINT, WPARAM};
        use windows_sys::Win32::UI::WindowsAndMessaging::*;
        let hwnd = window.hwnd().unwrap().0 as _;
        let menu = GetSystemMenu(hwnd, 0);
        let mut pt = POINT { x: 0, y: 0 };
        GetCursorPos(&mut pt);
        let cmd = TrackPopupMenu(menu, TPM_RETURNCMD | TPM_RIGHTBUTTON, pt.x, pt.y, 0, hwnd, std::ptr::null());
        if cmd != 0 {
            PostMessageW(hwnd, WM_SYSCOMMAND, cmd as WPARAM, 0 as LPARAM);
        }
    }
}

fn main() {
    // ADR app 0002: --mcp kiểm TRƯỚC Builder và single-instance.
    if std::env::args().any(|a| a == "--mcp") {
        log("mcp mode, exit");
        println!("mcp mode");
        return;
    }
    log("start");

    tauri::Builder::default()
        // single-instance phải là plugin đăng ký đầu tiên.
        .plugin(tauri_plugin_single_instance::init(|app, argv, _cwd| {
            log(&format!("second-instance argv={argv:?}"));
            show_main(app);
        }))
        .invoke_handler(tauri::generate_handler![snap_layout, system_menu])
        .setup(|app| {
            let open = MenuItem::with_id(app, "open", "Mở Snow Rise", true, None::<&str>)?;
            let quick = MenuItem::with_id(app, "quick-add", "Thêm việc nhanh", true, None::<&str>)?;
            let sep = PredefinedMenuItem::separator(app)?;
            let quit = MenuItem::with_id(app, "quit", "Thoát", true, None::<&str>)?;
            let menu = Menu::with_items(app, &[&open, &quick, &sep, &quit])?;

            TrayIconBuilder::with_id("main")
                .icon(app.default_window_icon().unwrap().clone())
                .tooltip("Snow Rise")
                .menu(&menu)
                .show_menu_on_left_click(false)
                .on_menu_event(|app, e| match e.id.as_ref() {
                    "open" => {
                        log("tray menu open");
                        show_main(app)
                    }
                    "quick-add" => log("tray menu quick-add"),
                    "quit" => {
                        log("tray menu quit");
                        app.exit(0)
                    }
                    _ => {}
                })
                .on_tray_icon_event(|tray, e| {
                    if let TrayIconEvent::Click {
                        button: MouseButton::Left,
                        button_state: MouseButtonState::Up,
                        ..
                    } = e
                    {
                        log("tray left click");
                        show_main(tray.app_handle());
                    }
                })
                .build(app)?;
            log("tray built");
            Ok(())
        })
        .on_window_event(|window, event| {
            // Đóng cửa sổ chính thì ẩn, app chạy nền ở khay.
            if let WindowEvent::CloseRequested { api, .. } = event {
                if window.label() == "main" {
                    log("close requested -> hide");
                    api.prevent_close();
                    let _ = window.hide();
                }
            }
        })
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
    log("exit");
}
