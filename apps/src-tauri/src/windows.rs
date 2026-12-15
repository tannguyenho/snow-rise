use tauri::{
    AppHandle, Manager, WebviewUrl, WebviewWindow, WebviewWindowBuilder, Window, WindowEvent,
};

use crate::error::Result;

pub const MAIN: &str = "main";
pub const WIDGET: &str = "widget";
pub const QUICK_ADD: &str = "quick-add";

/// Đưa cửa sổ chính lên trước: hiện, bỏ thu nhỏ, lấy focus.
pub fn show_main(app: &AppHandle) {
    if let Some(w) = app.get_webview_window(MAIN) {
        let _ = w.show();
        let _ = w.unminimize();
        let _ = w.set_focus();
    }
}

/// Widget nổi: tạo khi cần lần đầu, các lần sau chỉ hiện lại. Không giành focus (WIN-08).
pub fn show_widget(app: &AppHandle) -> Result<WebviewWindow> {
    let w = match app.get_webview_window(WIDGET) {
        Some(w) => w,
        None => WebviewWindowBuilder::new(app, WIDGET, WebviewUrl::App("widget.html".into()))
            .title("Snow Rise")
            .decorations(false)
            .resizable(false)
            .always_on_top(true)
            .skip_taskbar(true)
            .focused(false)
            .visible(false)
            .build()?,
    };
    w.show()?;
    Ok(w)
}

/// Cửa sổ Thêm việc nhanh: tạo khi cần lần đầu, ở giữa màn hình, nằm trên các cửa sổ khác (WIN-09).
pub fn show_quick_add(app: &AppHandle) -> Result<WebviewWindow> {
    let w = match app.get_webview_window(QUICK_ADD) {
        Some(w) => w,
        None => WebviewWindowBuilder::new(app, QUICK_ADD, WebviewUrl::App("quick-add.html".into()))
            .title("Thêm việc nhanh")
            .decorations(false)
            .resizable(false)
            .always_on_top(true)
            .skip_taskbar(true)
            .center()
            .visible(false)
            .build()?,
    };
    w.show()?;
    w.set_focus()?;
    Ok(w)
}

/// Cửa sổ phụ đóng thì chỉ ẩn, giữ renderer để mở lại nhanh (WIN-09).
/// Chưa có khay (#130) nên đóng cửa sổ chính là thoát hẳn, kể cả khi cửa sổ phụ đang ẩn.
pub fn on_window_event(window: &Window, event: &WindowEvent) {
    if let WindowEvent::CloseRequested { api, .. } = event {
        match window.label() {
            WIDGET | QUICK_ADD => {
                api.prevent_close();
                let _ = window.hide();
            }
            MAIN => window.app_handle().exit(0),
            _ => {}
        }
    }
}
