# Tauri 2 trên Windows: làm được gì cho tính năng riêng của Snow Rise

- **Ngày lấy:** 02/12/2026.
- **Câu hỏi:** issue [#4](https://github.com/tannguyenho/snow-rise/issues/4), đối chiếu `context/CONTEXT.md` mục 6.
- **Nguồn:** tài liệu v2.tauri.app; source repo `tauri-apps/tauri` (nhánh `dev`), `tauri-apps/plugins-workspace` (nhánh `v2`), `tauri-apps/window-vibrancy`, `tauri-apps/global-hotkey`, `zzzgydi/auto-launch`; issue trên GitHub của Tauri; Microsoft Learn. URL đầy đủ ghi ở từng ý và ở mục Nguồn cuối file.
- **Phiên bản tham chiếu** (crates.io, 02/12/2026): `tauri` 2.13.0 (28/11/2026), `window-vibrancy` 0.8.1 (chính `tauri` 2.13 dùng bản này), `tauri-plugin-global-shortcut` 2.4.1, `tauri-plugin-notification` 2.8.1, `tauri-plugin-autostart` 2.7.0, `tauri-plugin-single-instance` 2.5.5, `tauri-plugin-positioner` 2.4.0. Nguồn: `https://crates.io/api/v1/crates/<tên crate>`.

## Bảng tổng hợp

| Tính năng | Khả thi | Cách làm | Rủi ro chính |
|---|---|---|---|
| Mica cho cửa sổ, Acrylic dự phòng | Có giới hạn | `windowEffects` trong `tauri.conf.json` hoặc `setEffects([Effect.Mica])`, cửa sổ `transparent: true` | Mica chỉ có trên Windows 11; Windows 10 chỉ có Acrylic, giật khi kéo/đổi cỡ cửa sổ; Mica tự về màu đặc khi cửa sổ mất focus, tắt transparency, tiết kiệm pin |
| Widget nổi trên desktop | Có giới hạn | Cửa sổ phụ `decorations: false`, `transparent: true`, `alwaysOnTop` hoặc `alwaysOnBottom`, `skipTaskbar`, `setIgnoreCursorEvents` | Click-through chỉ bật/tắt cho cả cửa sổ, không theo từng vùng; bug mở: nền trong suốt có lúc thành đen (Win10 và Win11); `skipTaskbar` có bug mở trên Windows; thêm một WebView tốn RAM |
| Icon khay hệ thống có menu | Có | Feature `tray-icon` của `tauri`; `TrayIcon` + `Menu` | Thấp |
| Phím tắt toàn cục mở ô ghi nhanh khi cửa sổ chính đóng | Có, khi tiến trình còn chạy | `@tauri-apps/plugin-global-shortcut` 2.4.1 (`RegisterHotKey` của Windows); giữ app chạy nền ở khay | Phím có thể bị app khác chiếm (`AlreadyRegistered`); app đã thoát hẳn thì phím tắt chết; Windows có thể không cho cửa sổ giành focus |
| Cửa sổ toàn màn hình | Có | `setFullscreen(true)`, `set_fullscreen_on_monitor` | Thấp; bug mở với cửa sổ trong suốt không viền khi lên fullscreen |
| Toast notification | Có giới hạn | `@tauri-apps/plugin-notification` 2.8.1 | Có nút thao tác (từ 2.6.0), nhưng chỉ nhận click khi toast còn trên màn hình; **không** lên lịch được trên desktop; không đánh thức app đã tắt; chỉ chạy đúng với app đã cài |
| Tự khởi động cùng Windows | Có | `@tauri-apps/plugin-autostart` 2.7.0 (registry `...\CurrentVersion\Run`) | Người dùng tắt được trong Settings/Task Manager; nếu app chạy quyền admin thì ghi vào HKLM cho mọi user |
| Chạy nền khi đóng cửa sổ chính | Có | Chặn `CloseRequested` rồi `hide()`; chặn `RunEvent::ExitRequested` bằng `api.prevent_exit()`; kèm tray + `single-instance` | WebView2 vẫn giữ RAM nếu chỉ ẩn cửa sổ |
| Nhiều cửa sổ | Có | `WebviewWindowBuilder` / `new WebviewWindow(label)`; capability gán theo label | Mỗi cửa sổ là một WebView2 riêng: cùng browser process nhưng thêm renderer, RAM tăng theo số cửa sổ |

## Bối cảnh chung

### WebView2 và phiên bản Windows

- Tauri trên Windows chạy giao diện trong WebView2. "On Windows 10 (April 2018 release or later) and Windows 11, the WebView2 runtime is distributed as part of the operating system." Installer có các chế độ cài WebView2: `downloadBootstrapper` (mặc định), `embedBootstrapper` (+~1,8 MB), `offlineInstaller` (+~127 MB), `fixedVersion` (+~180 MB), `skip`. Nguồn: https://v2.tauri.app/distribute/windows-installer/
- Windows 10 Home/Pro hết hỗ trợ ngày 14/10/2025; 22H2 là bản cuối. Nguồn: https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro
- `tauri` 2.12 bỏ hỗ trợ Windows 7 (ghi chú trong `Cargo.toml` của plugin notification: "tauri 2.12 no longer supports Windows 7"). Nguồn: https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/Cargo.toml
- Hệ quả cho Snow Rise: nên coi Windows 11 là nền tảng chính, Windows 10 là "chạy được, hiệu ứng kém hơn".

### Quyền (capabilities)

- Tauri 2 chặn mọi API theo capability. Các API cửa sổ cần quyền `core:window:allow-…`, ví dụ `core:window:allow-set-effects`, `core:window:allow-set-always-on-top`, `core:window:allow-set-always-on-bottom`. Nguồn: https://v2.tauri.app/reference/javascript/api/namespacewindow/
- Plugin global-shortcut không bật quyền nào mặc định: "No features are enabled by default, as we believe the shortcuts can be inherently dangerous". Phải thêm `global-shortcut:allow-register`, `allow-unregister`, `allow-is-registered`. Nguồn: https://v2.tauri.app/plugin/global-shortcut/
- Autostart cần `autostart:allow-enable`, `autostart:allow-disable`, `autostart:allow-is-enabled`. Nguồn: https://v2.tauri.app/plugin/autostart/
- Capability gán theo label cửa sổ, nên widget và ô ghi nhanh có thể nhận ít quyền hơn cửa sổ chính. Nguồn: https://v2.tauri.app/security/capabilities/

### Chữ ký code và SmartScreen

- Không ký code thì người dùng tải về sẽ gặp cảnh báo SmartScreen; Windows 11 bật Smart App Control sẽ chặn hẳn app không ký. Từ 2024 chứng chỉ EV không còn được ưu tiên: "EV and OV certificates now build SmartScreen reputation the same way". Tauri có hướng dẫn ký bằng Azure Artifact Signing (trước gọi là Trusted Signing). Nguồn: https://v2.tauri.app/distribute/sign/windows/
- Liên quan trực tiếp tới tự khởi động và toast: hai tính năng này chỉ có ý nghĩa khi app đã được cài, nên bản phát hành 1.0 cần installer có ký.

## 1. Mica cho cửa sổ, Acrylic dự phòng

**Kết luận:** có giới hạn. Mica chỉ chạy trên Windows 11; Windows 10 dùng Acrylic. **Tự tin: cao.**

**Cách làm**

- Khai báo trong `tauri.conf.json` ở cửa sổ: `"transparent": true` và `"windowEffects": { "effects": ["mica"] }`, hoặc gọi `getCurrentWindow().setEffects({ effects: [Effect.Mica] })` lúc chạy. "Window effects. Requires the window to be transparent." Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-utils/src/config.rs và https://v2.tauri.app/reference/javascript/api/namespacewindow/
- Danh sách effect có thể chứa nhiều phần tử; "conflicting effects will apply the first one and ignore the rest" (cùng nguồn `config.rs`). Vì vậy dự phòng Acrylic cho Windows 10 nên làm bằng code: kiểm tra phiên bản Windows rồi gọi `setEffects` với `Mica` hoặc `Acrylic`, thay vì trông vào thứ tự trong config. (Suy luận từ hành vi "apply the first one"; nên thử lại trên Windows 10.)
- Tauri gọi crate `window-vibrancy` 0.8.1 bên trong (`crates/tauri/Cargo.toml`), nên không cần thêm crate này trực tiếp. Thêm trực tiếp một bản khác có thể xung đột (issue mở #15478, gặp trên macOS). Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/Cargo.toml, https://github.com/tauri-apps/tauri/issues/15478

**Giới hạn theo phiên bản Windows** (từ tài liệu JS API và README `window-vibrancy`)

| Effect | Windows hỗ trợ | Ghi chú |
|---|---|---|
| `mica` | Windows 11 | Build ≥ 22523 dùng API chính thức `DWMWA_SYSTEMBACKDROP_TYPE = DWMSBT_MAINWINDOW`; build 22000–22522 dùng thuộc tính không tài liệu `DWMWA_MICA_EFFECT` (1029) |
| `tabbed` (Mica Alt) | Windows 11 | Cần build ≥ 22523 |
| `acrylic` | Windows 10 v1809+ và 11 | "bad performance when resizing/dragging the window on Windows 10 v1903+ and Windows 11 build 22000". Từ build 22523 dùng `DWMSBT_TRANSIENTWINDOW` (API chính thức) |
| `blur` | Windows 7/10/11 (22H1) | "bad performance when resizing/dragging the window on Windows 11 build 22621" |

Nguồn: https://v2.tauri.app/reference/javascript/api/namespacewindow/, https://github.com/tauri-apps/window-vibrancy, https://github.com/tauri-apps/window-vibrancy/blob/dev/src/windows.rs

**Giới hạn và rủi ro khác**

- Theo Microsoft, Mica tự chuyển về màu đặc khi: người dùng tắt transparency trong Settings > Personalization > Color, bật Battery Saver, máy cấu hình thấp, **cửa sổ mất focus**, hoặc Windows build dưới 22000. Thiết kế Snow Rise phải đẹp cả ở trạng thái màu đặc này. Nguồn: https://learn.microsoft.com/en-us/windows/apps/design/style/mica
- Microsoft khuyên đặt nền trong suốt cho mọi lớp để Mica lộ ra, và chỉ dùng Mica ở lớp nền của cửa sổ, kèm một lớp nội dung màu mờ phía trên (cùng nguồn). Với WebView, nghĩa là `body`/`html` phải có nền trong suốt ở vùng muốn thấy Mica.
- Mica "only samples the desktop wallpaper once", nên nhẹ hơn Acrylic về hiệu năng (cùng nguồn).
- Muốn Mica lan lên thanh tiêu đề thì phải tự vẽ title bar (`decorations: false` hoặc title bar trong suốt). Microsoft khuyên Mica "should be visible in the title bar" (cùng nguồn). Với cửa sổ có decorations hoặc shadow, Tauri trỏ tới một workaround: https://github.com/tauri-apps/tao/issues/72#issuecomment-975607891 (ghi trong `config.rs`).
- Cửa sổ trong suốt dễ bị chớp trắng khi mở; Tauri có tuỳ chọn `noRedirectionBitmap` (đặt `WS_EX_NOREDIRECTIONBITMAP`) để tránh. Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-utils/src/config.rs
- Bug mở #12854: dùng mẹo ẩn/hiện cửa sổ để tránh chớp trắng thì Acrylic bị đổi thành Mica (Windows 11 build 26100). Nguồn: https://github.com/tauri-apps/tauri/issues/12854
- Màu tint (`color`) chỉ tác dụng với Blur/Acrylic trên Windows 10 v1903+, không tác dụng trên Windows 11. Nguồn: `config.rs` (như trên).

## 2. Widget nổi trên desktop

**Kết luận:** có giới hạn. Dựng được bằng API cửa sổ có sẵn, nhưng click-through theo vùng và độ ổn định của nền trong suốt là hai điểm phải prototype. **Tự tin: trung bình.**

**Cách làm**

- Tạo cửa sổ phụ (label riêng, ví dụ `widget`) với: `decorations: false` (không viền), `transparent: true` (nền trong suốt), `shadow: false`, `skipTaskbar: true`, `resizable: false`, và một trong hai:
  - **Luôn nằm trên:** `alwaysOnTop: true` / `setAlwaysOnTop(true)`.
  - **Ghim xuống desktop:** `alwaysOnBottom: true` / `setAlwaysOnBottom(true)` ("Whether the window should always be below other windows").
  Nguồn: https://v2.tauri.app/reference/javascript/api/namespacewindow/, https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-utils/src/config.rs
- Click-through: `setIgnoreCursorEvents(true)` ("Ignores the window cursor events"). Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/src/window/mod.rs
- Không cho widget giành focus khi hiện: `focus: false`, `focusable: false` (config) hoặc `setFocusable`. Nguồn: `config.rs` và tài liệu JS API như trên.
- Kéo widget đi chỗ khác: `startDragging()` hoặc thuộc tính `data-tauri-drag-region`. Nguồn: `window/mod.rs` (`start_dragging`), https://v2.tauri.app/learn/window-customization/
- Đặt vị trí theo góc màn hình hoặc cạnh icon khay: `tauri-plugin-positioner` 2.4.0. Nguồn: https://v2.tauri.app/plugin/positioner/

**Giới hạn và rủi ro**

- **Click-through chỉ theo cả cửa sổ.** `set_ignore_cursor_events` bật/tắt cho toàn cửa sổ; không có chế độ "chỉ vùng trong suốt mới cho click xuyên qua" như Electron (`setIgnoreMouseEvents` với `forward`). Yêu cầu này từng được đề xuất ở #2090 và đóng năm 2021 mà không có API theo vùng; #10564 (mở) xin API này cho `Webview`. Cách thường làm là theo dõi vị trí chuột rồi bật/tắt liên tục. Nguồn: https://github.com/tauri-apps/tauri/issues/2090, https://github.com/tauri-apps/tauri/issues/10564
- **Nền trong suốt thỉnh thoảng thành đen.** Bug mở #15947 (Windows 10): cửa sổ trong suốt `alwaysOnTop`, khi bật/tắt `set_ignore_cursor_events` liên tục hoặc khi thu nhỏ, đôi khi vùng trong suốt hoặc cả hình nền desktop hiện đen. Bug mở #16341 (Windows 11): cửa sổ trong suốt chạy lâu có lúc nền thành đen, nghi liên quan sự kiện đổi màn hình. Cả hai đúng dạng widget Snow Rise định làm. Nguồn: https://github.com/tauri-apps/tauri/issues/15947, https://github.com/tauri-apps/tauri/issues/16341
- **`skipTaskbar` có bug mở trên Windows** (#10422, Windows 10, báo từ bản beta 2.0); cần kiểm lại trên `tauri` 2.13. Nguồn: https://github.com/tauri-apps/tauri/issues/10422
- **`alwaysOnBottom` lúc tạo cửa sổ** từng không có tác dụng trên Windows (#9597, đã đóng 29/04/2024). Nguồn: https://github.com/tauri-apps/tauri/issues/9597
- **Desktop ảo:** `visibleOnAllWorkspaces` "Windows / iOS / Android: Unsupported", nên widget chỉ hiện trên desktop ảo nơi nó được tạo. Nguồn: `config.rs` (như trên).
- **Chưa tìm thấy nguồn chính thức** về hành vi của cửa sổ `alwaysOnBottom` khi người dùng bấm Win+D (Show desktop). Cần kiểm bằng prototype.
- **RAM:** widget là thêm một WebView2. Xem mục 9.

## 3. Icon khay hệ thống có menu

**Kết luận:** có. **Tự tin: cao.**

- Bật feature `tray-icon` của crate `tauri` (`tauri = { version = "2", features = ["tray-icon"] }`). Dựng bằng `TrayIcon.new({ menu, ... })` + `Menu.new({ items })` ở JS, hoặc `TrayIconBuilder` + `Menu::with_items` ở Rust. Bắt sự kiện menu qua `action` (JS) / `on_menu_event` (Rust). Nguồn: https://v2.tauri.app/learn/system-tray/
- "By default the menu is displayed on both left and right clicks"; đổi bằng `showMenuOnLeftClick` / `show_menu_on_left_click()`, để click trái mở cửa sổ còn click phải mở menu. Sự kiện click, double-click, enter, move, leave của icon có trên Windows (chỉ Linux không phát). Nguồn: https://v2.tauri.app/learn/system-tray/
- `tauri` 2.13 dùng crate `tray-icon` 0.27. Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/Cargo.toml
- Rủi ro: thấp. Icon khay là nền cho mục 4 và 8 (app chạy nền cần một chỗ để người dùng mở lại hoặc thoát).

## 4. Phím tắt toàn cục mở ô ghi nhanh khi cửa sổ chính đóng

**Kết luận:** có, với điều kiện tiến trình app vẫn đang chạy (ở khay). App đã thoát hẳn thì không có phím tắt. **Tự tin: cao** cho phần đăng ký phím; **trung bình** cho việc ô ghi nhanh luôn giành được focus.

**Cách làm**

- `tauri-plugin-global-shortcut` 2.4.1 / `@tauri-apps/plugin-global-shortcut`. Ví dụ JS: `register('CommandOrControl+Shift+C', () => …)`. Rust: đăng ký qua builder của plugin, xử lý trạng thái `Pressed`/`Released`. Hỗ trợ Windows, Linux, macOS; cần Rust ≥ 1.94. Nguồn: https://v2.tauri.app/plugin/global-shortcut/
- Trên Windows, crate `global-hotkey` (do Tauri duy trì) dùng `RegisterHotKey` của Win32 trên một cửa sổ ẩn và nhận `WM_HOTKEY`. Phím đăng ký ở mức tiến trình, không phụ thuộc cửa sổ chính đang mở hay ẩn. Nguồn: https://github.com/tauri-apps/global-hotkey/blob/dev/src/platform_impl/windows/mod.rs
- Nên đăng ký phím ở phía Rust (trong `setup`), vì nếu đăng ký ở JS của cửa sổ chính thì callback gắn với WebView đó. (Suy luận từ việc callback JS chạy trong webview; nên kiểm khi prototype.)
- Ô ghi nhanh: một cửa sổ nhỏ riêng (label `quick-capture`), tạo sẵn và ẩn lúc khởi động để hiện tức thì; khi nhận phím thì `show()` + `setFocus()`, khi xong thì `hide()`.
- Kết hợp với mục 7 (tự khởi động) và mục 8 (chạy nền) để phím tắt luôn sẵn sàng.

**Giới hạn và rủi ro**

- **Phím đã bị chiếm:** nếu app khác đã đăng ký cùng tổ hợp, Windows trả `ERROR_HOTKEY_ALREADY_REGISTERED` và crate trả lỗi `AlreadyRegistered`. Cần cho người dùng đổi phím và báo lỗi rõ. Nguồn: https://github.com/tauri-apps/global-hotkey/blob/dev/src/platform_impl/windows/mod.rs
- **Giành focus:** Windows hạn chế tiến trình nào được đưa cửa sổ lên trước. Một trong các điều kiện cho phép là "The calling process received the last input event"; ngoài ra "It is possible for a process to be denied the right to set the foreground window even if it meets these conditions", khi đó Windows chỉ nhấp nháy nút trên taskbar. Do app vừa nhận phím tắt nên nhiều khả năng được phép, nhưng phải kiểm trên máy thật. Nguồn: https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setforegroundwindow
- **Bộ gõ tiếng Việt / IME:** bug mở #15436: trong WebView2, ô nhập đã có sẵn chữ thì lần focus đầu làm IME TSF (thử với bộ gõ CJK) bị treo. Ô ghi nhanh thường trống nên ít bị, nhưng nên thử với bộ gõ tiếng Việt có sẵn của Windows (cũng chạy qua TSF). Nguồn: https://github.com/tauri-apps/tauri/issues/15436

## 5. Cửa sổ toàn màn hình (Morning Rise)

**Kết luận:** có. **Tự tin: cao.**

- `setFullscreen(true)` / `set_fullscreen`, hoặc `set_fullscreen_on_monitor(position)` để chọn màn hình. `set_simple_fullscreen` trên Windows "Falls back to `set_fullscreen`". Quyền: `core:window:allow-set-fullscreen`. Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/src/window/mod.rs, https://v2.tauri.app/reference/javascript/api/namespacewindow/
- Rủi ro: bug mở #7369 (Windows 11 build 22621): cửa sổ `transparent` + `decorations: false` khi chuyển sang fullscreen hiện nhãn "Tao Window" và một dải xanh. Nếu Morning Rise dùng cửa sổ chính có Mica (trong suốt), cần thử; cách tránh an toàn là mở Morning Rise fullscreen bằng một cửa sổ riêng không trong suốt, nền tự vẽ. Nguồn: https://github.com/tauri-apps/tauri/issues/7369
- Mica không có ý nghĩa khi toàn màn hình (không còn desktop phía sau), nên Morning Rise toàn màn hình nên dùng nền tự vẽ.

## 6. Toast notification

**Kết luận:** có giới hạn. **Tự tin: cao** (đọc từ source plugin 2.8.1).

**Làm được**

- `tauri-plugin-notification` 2.8.1 / `@tauri-apps/plugin-notification`, hỗ trợ Windows. Trên desktop chỉ dùng "the title, body, icon, sound and the actions of the action type". Nguồn: https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/src/desktop.rs
- **Nút thao tác: có**, từ bản 2.6.0: "Report actions on desktop: a click on a notification (`tap`) or on one of the actions of its action type reaches `onAction` and the new Rust `Notification::on_action`". Cách dùng: `registerActionTypes` để khai báo các nút, gán `actionTypeId` cho thông báo, nghe `onAction`. Nút chỉ hiện khi có listener (không có ai nghe thì plugin ẩn nút). Nguồn: https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/CHANGELOG.md, `desktop.rs` (như trên)
- Lưu ý: trang tài liệu https://v2.tauri.app/plugin/notification/ vẫn ghi Actions là "Mobile Only" — tài liệu chưa cập nhật theo source/CHANGELOG.

**Không làm được / giới hạn**

- **Windows chỉ báo click khi toast còn trên màn hình**: "a click is only reported while the toast is on screen, not once it moved to the Action Center". Nguồn: `desktop.rs` (như trên)
- **Không lên lịch trên desktop**: "the scheduling and grouping options are ignored" trên desktop. Nguồn: `desktop.rs` (như trên)
- **Không đánh thức app đã tắt.** Plugin dùng `notify-rust` 4.18+ trên Windows; không có đăng ký COM activator. Theo Microsoft, để click vào toast mở được app khi app không chạy, app phải đăng ký `ToastNotificationActivation` với một `ToastActivatorCLSID` và COM server; Windows sẽ khởi động app qua COM. Nguồn: https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/Cargo.toml, https://learn.microsoft.com/en-us/windows/apps/develop/notifications/app-notifications/app-notifications-quickstart
- **Chỉ chạy đúng với app đã cài**: "Only works for installed apps. Shows powershell name & icon in development." Lý do: Windows định danh app qua AppUserModelID gắn trên shortcut Start menu; installer NSIS và MSI của Tauri gắn AUMID bằng `identifier` của app lên shortcut. Nguồn: https://v2.tauri.app/plugin/notification/, https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-bundler/src/bundle/windows/nsis/includes/shortcuts.nsh, https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-bundler/src/bundle/windows/msi/main.wxs
- **Không hiện khi app chạy quyền admin**: "App notifications aren't supported for elevated (admin) apps." Nguồn: https://learn.microsoft.com/en-us/windows/apps/develop/notifications/app-notifications/app-notifications-quickstart
- Không gỡ được toast đã hiện trên Windows ("`notify-rust` cannot remove a shown notification there"). Nguồn: `desktop.rs` (như trên)

**Lên lịch khi app không chạy**

- Windows có sẵn cơ chế: `ScheduledToastNotification` + `ToastNotifier.AddToSchedule`, hiện "regardless of whether your app is running at that time". Có cửa sổ giao 5 phút: máy tắt quá 5 phút quanh giờ hẹn thì toast bị bỏ. Nguồn: https://learn.microsoft.com/en-us/windows/apps/design/shell/tiles-and-notifications/scheduled-toast
- Plugin Tauri không bọc API này. Muốn dùng thì phải tự gọi WinRT từ Rust (crate `windows`) với AUMID của app đã cài; click vào toast lúc app tắt vẫn cần COM activator như trên. Đây là việc tự viết, không có plugin chính thức. **Tự tin: trung bình** (chưa thử).
- Cách đơn giản hơn cho 1.0: app chạy nền ở khay + tự khởi động (mục 7, 8), tự hẹn giờ trong tiến trình rồi gọi plugin notification.

## 7. Tự khởi động cùng Windows

**Kết luận:** có. **Tự tin: cao.**

- `tauri-plugin-autostart` 2.7.0 / `@tauri-apps/plugin-autostart`: `enable()`, `disable()`, `isEnabled()`; truyền được tham số khởi động (ví dụ `--minimized` để khởi động thẳng vào khay). Nguồn: https://v2.tauri.app/plugin/autostart/
- Trên Windows plugin dùng crate `auto-launch` 0.6, ghi giá trị vào `SOFTWARE\Microsoft\Windows\CurrentVersion\Run` và đặt cờ "enabled" ở `...\Explorer\StartupApproved\Run` (chỗ Task Manager/Settings dùng để bật tắt). Nguồn: https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/autostart/src/lib.rs, https://github.com/zzzgydi/auto-launch/blob/main/src/windows.rs
- Plugin không đặt chế độ, nên `auto-launch` dùng mặc định `WindowsEnableMode::Dynamic`: "Dynamically tries to enable the auto launch for the system (admin privileges required), fallbacks to the current user". Bình thường app không chạy admin nên ghi vào HKCU (chỉ user hiện tại, không cần quyền). Nếu app lỡ chạy quyền admin thì sẽ ghi HKLM cho mọi user. Nguồn: https://github.com/zzzgydi/auto-launch/blob/main/src/lib.rs
- Rủi ro: người dùng tắt được trong Task Manager/Settings > Apps > Startup; gọi `enable()` lại sẽ ghi đè cờ đó, nên app chỉ nên bật khi người dùng chọn, và đọc `isEnabled()` để hiển thị đúng. Đường dẫn ghi vào registry là đường dẫn exe hiện tại, nên chỉ bật từ bản đã cài.

## 8. Chạy nền khi đóng cửa sổ chính

**Kết luận:** có. **Tự tin: cao.**

- Chặn đóng cửa sổ: lắng nghe `onCloseRequested` (JS, gọi `event.preventDefault()`) hoặc `WindowEvent::CloseRequested` (Rust, `api.prevent_close()`), rồi `hide()` cửa sổ. Nguồn: https://v2.tauri.app/reference/javascript/api/namespacewindow/
- Không cho app thoát khi đóng cửa sổ cuối: trong `app.run`, bắt `RunEvent::ExitRequested { api, .. }` và gọi `api.prevent_exit()`. `code` là `None` khi người dùng đóng, `Some` khi app gọi `exit()`, nên vẫn thoát được từ menu khay. Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/src/app.rs
- Mở lại khi người dùng chạy exe lần nữa: `tauri-plugin-single-instance` 2.5.5, chuyển tham số sang tiến trình đang chạy để nó hiện cửa sổ. Nguồn: https://v2.tauri.app/plugin/single-instance/
- Rủi ro: chỉ `hide()` thì WebView2 của cửa sổ đó vẫn sống và giữ RAM; muốn nhẹ hơn thì `destroy()` cửa sổ chính và tạo lại khi mở (chậm hơn khi mở lại). Đây là đánh đổi cần đo ở prototype.

## 9. Nhiều cửa sổ

**Kết luận:** có. **Tự tin: cao** về khả năng; **trung bình** về chi phí RAM (chưa có số đo chính thức).

- Tạo cửa sổ bằng `WebviewWindowBuilder::new(app, "label", WebviewUrl::App(...))` (Rust) hoặc `new WebviewWindow('label', {...})` (JS), hoặc khai báo nhiều cửa sổ trong `app.windows` của `tauri.conf.json`. Nguồn: https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/src/window/mod.rs, https://v2.tauri.app/reference/javascript/api/namespacewindow/
- Capability gán theo label, nên mỗi cửa sổ có tập quyền riêng. Nguồn: https://v2.tauri.app/security/capabilities/
- Chi phí: mỗi cửa sổ là một instance WebView2. Theo Microsoft, các WebView2 dùng chung user data folder thì chung **một** browser process (cùng GPU process và các process phụ), nhưng "creating a new WebView2 instance … will usually start a new renderer process" tuỳ site isolation và origin. Nghĩa là thêm cửa sổ (widget, ô ghi nhanh) thêm chủ yếu chi phí renderer, không nhân đôi cả bộ. Nguồn: https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/process-model
- Không có số RAM chính thức từ Tauri hay Microsoft cho mỗi cửa sổ; cần đo bằng Task Manager trên prototype với 3 cửa sổ (chính, widget, ô ghi nhanh).

## Gợi ý cho Snow Rise

Phần này là suy luận từ các nguồn trên, không phải quyết định.

1. Coi Windows 11 là nền chính. Windows 10: Acrylic thay Mica hoặc nền đặc; giao diện phải đẹp cả khi Mica rơi về màu đặc.
2. Mô hình chạy: một tiến trình sống ở khay (tray + `prevent_exit` + `single-instance` + autostart tuỳ chọn) giữ phím tắt, hẹn giờ thông báo, và widget. Đây là điều kiện cho cả phím tắt ghi nhanh lẫn thông báo đúng giờ.
3. Thông báo 1.0: dùng plugin notification với nút thao tác khi app đang chạy; không hứa "thông báo khi app đã tắt" cho tới khi có prototype gọi `ScheduledToastNotification` trực tiếp.
4. Widget là phần rủi ro nhất: nên prototype sớm với `transparent` + `alwaysOnBottom`/`alwaysOnTop` + click-through, chạy vài giờ trên cả Windows 10 và 11 để bắt lỗi nền đen (#15947, #16341), kiểm Win+D và `skipTaskbar`.
5. Cần installer có ký code cho bản phát hành, vì toast và autostart chỉ chạy đúng khi app đã cài, và SmartScreen/Smart App Control chặn app không ký.

## Nguồn

Tauri, tài liệu:
- https://v2.tauri.app/reference/javascript/api/namespacewindow/
- https://v2.tauri.app/learn/system-tray/
- https://v2.tauri.app/learn/window-customization/
- https://v2.tauri.app/plugin/global-shortcut/
- https://v2.tauri.app/plugin/notification/
- https://v2.tauri.app/plugin/autostart/
- https://v2.tauri.app/plugin/single-instance/
- https://v2.tauri.app/plugin/positioner/
- https://v2.tauri.app/security/capabilities/
- https://v2.tauri.app/distribute/windows-installer/
- https://v2.tauri.app/distribute/sign/windows/

Tauri, source:
- https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-utils/src/config.rs
- https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/src/window/mod.rs
- https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/src/app.rs
- https://github.com/tauri-apps/tauri/blob/dev/crates/tauri/Cargo.toml
- https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-bundler/src/bundle/windows/nsis/includes/shortcuts.nsh
- https://github.com/tauri-apps/tauri/blob/dev/crates/tauri-bundler/src/bundle/windows/msi/main.wxs
- https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/src/desktop.rs
- https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/Cargo.toml
- https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/notification/CHANGELOG.md
- https://github.com/tauri-apps/plugins-workspace/blob/v2/plugins/autostart/src/lib.rs
- https://github.com/tauri-apps/window-vibrancy (README) và https://github.com/tauri-apps/window-vibrancy/blob/dev/src/windows.rs
- https://github.com/tauri-apps/global-hotkey/blob/dev/src/platform_impl/windows/mod.rs
- https://github.com/zzzgydi/auto-launch/blob/main/src/lib.rs và https://github.com/zzzgydi/auto-launch/blob/main/src/windows.rs

Tauri, issue:
- https://github.com/tauri-apps/tauri/issues/2090 (click-through theo vùng, đóng 2021)
- https://github.com/tauri-apps/tauri/issues/7369 (fullscreen + transparent, mở)
- https://github.com/tauri-apps/tauri/issues/9597 (`always_on_bottom`, đóng 2024)
- https://github.com/tauri-apps/tauri/issues/10422 (`skipTaskbar` Windows, mở)
- https://github.com/tauri-apps/tauri/issues/10564 (ignore cursor events cho Webview, mở)
- https://github.com/tauri-apps/tauri/issues/12854 (Acrylic thành Mica, mở)
- https://github.com/tauri-apps/tauri/issues/15436 (IME TSF trong WebView2, mở)
- https://github.com/tauri-apps/tauri/issues/15478 (xung đột phiên bản `window-vibrancy`, mở)
- https://github.com/tauri-apps/tauri/issues/15947 (nền trong suốt thành đen, Windows 10, mở)
- https://github.com/tauri-apps/tauri/issues/16341 (nền trong suốt thành đen, Windows 11, mở)

Microsoft Learn:
- https://learn.microsoft.com/en-us/windows/apps/design/style/mica
- https://learn.microsoft.com/en-us/windows/apps/desktop/modernize/ui/apply-mica-win32
- https://learn.microsoft.com/en-us/windows/apps/design/shell/tiles-and-notifications/scheduled-toast
- https://learn.microsoft.com/en-us/windows/apps/develop/notifications/app-notifications/app-notifications-quickstart
- https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setforegroundwindow
- https://learn.microsoft.com/en-us/microsoft-edge/webview2/concepts/process-model
- https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro

Phiên bản crate: https://crates.io/api/v1/crates/tauri (và tương tự cho từng crate kể trên), lấy 02/12/2026.
