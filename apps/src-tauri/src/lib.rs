pub mod error;
pub mod windows;

pub fn run() {
    tauri::Builder::default()
        // Mở lần hai thì đưa cửa sổ đang chạy lên, không có tiến trình thứ hai (WIN-01, CLD-07).
        .plugin(tauri_plugin_single_instance::init(|app, _args, _cwd| {
            windows::show_main(app)
        }))
        .on_window_event(windows::on_window_event)
        .run(tauri::generate_context!())
        .expect("không khởi động được Snow Rise");
}

#[cfg(test)]
mod capability_tests {
    use tauri::ipc::{CallbackFn, InvokeBody};
    use tauri::test::{INVOKE_KEY, get_ipc_response, mock_builder};
    use tauri::webview::InvokeRequest;
    use tauri::{Manager, WebviewUrl, WebviewWindowBuilder};

    fn invoke(window: &str, cmd: &str) -> Result<(), serde_json::Value> {
        let app = mock_builder()
            .build(tauri::generate_context!("tauri.conf.json", test = true))
            .unwrap();
        let webview = match app.get_webview_window(window) {
            Some(w) => w,
            None => WebviewWindowBuilder::new(&app, window, WebviewUrl::default())
                .build()
                .unwrap(),
        };
        let request = InvokeRequest {
            cmd: cmd.into(),
            callback: CallbackFn(0),
            error: CallbackFn(1),
            // Origin của frontend đóng gói trên Windows.
            url: "http://tauri.localhost".parse().unwrap(),
            body: InvokeBody::default(),
            headers: Default::default(),
            invoke_key: INVOKE_KEY.to_string(),
        };
        get_ipc_response(&webview, request).map(|_| ())
    }

    fn denied(res: &Result<(), serde_json::Value>) -> bool {
        matches!(res, Err(v) if v.to_string().contains("not allowed"))
    }

    // Quyền có khai trong capabilities/main.json thì qua lớp ACL.
    #[test]
    fn main_window_may_query_maximized() {
        let res = invoke("main", "plugin:window|is_maximized");
        assert!(res.is_ok(), "{res:?}");
    }

    // Bấm đúp vùng kéo ở header thì phóng to hay khôi phục (FR-WIN-15).
    #[test]
    fn main_window_may_toggle_maximize_from_drag_region() {
        let res = invoke("main", "plugin:window|internal_toggle_maximize");
        assert!(!denied(&res), "{res:?}");
    }

    // Command không khai trong capability của cửa sổ thì bị từ chối (#87).
    #[test]
    fn main_window_cannot_call_undeclared_command() {
        let res = invoke("main", "plugin:window|set_title");
        assert!(denied(&res), "{res:?}");
    }

    // Widget và Thêm việc nhanh chưa có quyền nào.
    #[test]
    fn secondary_windows_have_no_permissions() {
        assert!(denied(&invoke("widget", "plugin:window|minimize")));
        assert!(denied(&invoke("quick-add", "plugin:window|minimize")));
    }
}
