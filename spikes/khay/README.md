# Spike #119: khay, single instance, chạy nền, cửa sổ không thanh tiêu đề

Dùng xong bỏ, không merge. Kết quả ở comment của #119.

## Chạy

```powershell
cd spikes/khay
npm install
npx tauri dev                    # hoặc: npx tauri build --no-bundle
```

Log sự kiện ghi vào `%TEMP%\spike-khay.log`.

## Bấm thử (cần người)

1. Kéo vùng header (chữ "Snow Rise · spike khay") → cửa sổ di chuyển.
2. Bấm đúp vùng header → phóng to; bấm đúp lần nữa → về cũ.
3. Chuột phải vùng header → menu hệ thống của Windows (Khôi phục, Di chuyển, Kích thước, Thu nhỏ, Phóng to, Đóng). Thử thêm Alt+Space.
4. Rê chuột lên □ khoảng nửa giây → bảng Snap Layouts hiện (Win+Z). Thử thêm Win+← / Win+→ / Win+↑.
5. Kéo cửa sổ lên mép trên màn hình → thanh Snap hiện; kéo mép cửa sổ → đổi cỡ.
6. Bấm × → cửa sổ ẩn, icon vẫn ở khay. Bấm trái icon khay → cửa sổ hiện lại.
7. Chuột phải icon khay → menu Mở Snow Rise · Thêm việc nhanh · Thoát. Thoát → app tắt hẳn.
8. Khi app đang chạy, mở exe lần hai → không có cửa sổ thứ hai, cửa sổ cũ được đưa lên.
