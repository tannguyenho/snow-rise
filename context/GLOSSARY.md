# Snow Rise — lập kế hoạch ngày

## Thời gian

**Ngày làm việc**:
Một ngày lịch từ 00:00 tới 24:00 theo timezone của người dùng. Mọi khái niệm "hôm nay", "ngày mai", "ngày của việc" đều chỉ ngày làm việc. Bỏ mốc đầu ngày: việc làm quá nửa đêm thuộc ngày mới, timebox lúc 01:00 nằm ở ngày hôm sau (chốt 04/12/2026, #16, thay định nghĩa "từ mốc đầu ngày tới mốc đầu ngày hôm sau"). Đổi timezone thì "hôm nay" không đi lùi: là ngày lớn hơn giữa ngày đang giữ và ngày lịch theo timezone mới, sang ngày lúc 00:00 theo timezone mới; nên một ngày có thể ngắn hay dài hơn 24 giờ (chốt 08/12/2026, #74).
_Avoid_: mốc đầu ngày, day_start_time, ngày bắt đầu lúc 04:00

**Tuần**:
Bảy ngày làm việc liên tiếp từ Thứ Hai tới Chủ Nhật theo ISO 8601, tính cả những ngày không nằm trong lịch làm việc. Mọi số liệu "của tuần" đều theo tuần này (chốt 02/12/2026, #9).
_Avoid_: tuần bắt đầu Chủ Nhật, 7 ngày gần nhất

**Lịch làm việc**:
Các ngày làm việc trong tuần và **giờ làm** (giờ bắt đầu – giờ kết thúc). Bản 1.0: ngày làm việc cố định Thứ Hai–Thứ Sáu, người dùng không đổi được; một giờ làm áp cho mọi ngày, kể cả Thứ Bảy và Chủ Nhật, hỏi ở onboarding và chỉnh trong Cài đặt. Chọn ngày làm việc và giờ làm riêng từng ngày là việc sau 1.0 (chốt 08/12/2026, #74, thay "Cài đặt chỉnh riêng từng ngày"). Giờ làm là khoảng người dùng và agent lập kế hoạch: lịch tô nhạt phần ngoài giờ làm, timebox tạm chỉ xếp trong giờ làm. "Ngày làm việc kế tiếp" bỏ qua các ngày không nằm trong lịch làm việc (giờ làm chốt 04/12/2026, #16).
_Avoid_: work schedule, giờ hành chính

**Bản ghi thời gian**:
Một khoảng thời gian thực tế người dùng đã làm cho một việc, từ timer hoặc nhập tay; có thể gắn với một subtask của việc. Mỗi bản ghi nằm trọn trong một ngày làm việc: lần chạy qua 00:00 được tách thành hai bản ghi của cùng việc, mỗi ngày một bản (chốt 04/12/2026, #17, thay "thuộc về ngày làm việc của thời điểm bắt đầu"). Lần chạy timer dưới 5 phút không thành bản ghi, trừ khi nó kết thúc bằng xong việc hay xong subtask (chốt 04/12/2026, #17).
_Avoid_: TimeEntry (trong văn bản nghiệp vụ), log giờ

**Thời lượng dự kiến**:
Số giờ người dùng định dành cho một việc khi lập kế hoạch. Nhãn trên giao diện là "Kế hoạch", đi thành cặp với "Thực tế" (chốt 03/12/2026, #12). Mọi việc luôn có thời lượng dự kiến, mặc định 30 phút; việc mới trùng tiêu đề với một việc đã có thì lấy thời lượng dự kiến của việc đó (chốt 04/12/2026, #15, thay quyết định "Kế hoạch có thể trống").
_Avoid_: estimate, planned time (trong văn bản nghiệp vụ), ước lượng

**Thời gian thực tế**:
Tổng các bản ghi thời gian của một việc, kể cả bản ghi gắn với subtask; thời gian thực tế của một subtask là tổng bản ghi gắn với nó (chốt 04/12/2026, #17). Việc đã xong mà chưa có bản ghi nào thì số liệu tổng kết lấy thời lượng dự kiến thay vào; việc chưa xong mà chưa có bản ghi thì tính 0 (chốt 02/12/2026; làm rõ 03/12/2026, #14).
_Avoid_: actual time (trong văn bản nghiệp vụ), thời gian hoàn thành

**Chế độ tập trung**:
Màn làm một việc duy nhất, nằm ngay trong cửa sổ app (không chuyển sang toàn màn hình): thanh điều hướng trái thu lại, thanh bên ẩn. Bấm ▶ trên một việc là chạy timer và mở màn này; vào từ thanh điều hướng thì chỉ hiện việc, chưa chạy timer. Dừng timer thì tạo một bản ghi thời gian, chạy lại là một bản ghi mới, không có trạng thái tạm dừng. Mỗi lúc chỉ một timer chạy; rời màn Tập trung thì timer vẫn chạy (chốt 04/12/2026, #17, thay "mở toàn màn hình, che cả taskbar"). Trên giao diện, chạy timer gọi là "bấm giờ", chỉ dùng như động từ; không có chữ "timer" (chốt 14/12/2026, #100).
_Avoid_: focus mode (trong văn bản nghiệp vụ), Pomodoro, toàn màn hình

**Tự dừng**:
Timer dừng mà người dùng không bấm: khi khoá màn hình, máy ngủ hoặc ngủ đông, thoát app, tắt máy, hay app bị tắt đột ngột. Bản ghi kết thúc lúc đó và timebox đang diễn ra bị cắt theo; khác với ⏸, vốn không cắt timebox. Mở khoá hay máy thức dậy thì timer không tự chạy lại (chốt 05/12/2026, #17, [ADR-0022](../docs/adr/0022-timer-tu-dung-khi-roi-may-ban-ghi-khong-qua-0h.md), thay "timer vẫn chạy khi app tắt").
_Avoid_: auto-pause, idle

**Widget nổi**:
Cửa sổ nhỏ luôn nằm trên các cửa sổ khác, tự hiện khi có timer đang chạy mà người dùng rời cửa sổ app, và ẩn khi người dùng quay lại app. Hiện đúng một dòng đang làm (việc hoặc subtask, không cả hai), Thực tế / Kế hoạch của dòng đó, và các nút dừng hay chạy, xong, nghỉ (chốt 05/12/2026, #17). Trên giao diện không gọi tên; công tắc ở Cài đặt › Tập trung là "Hiện việc đang bấm giờ khi rời Snow Rise" (chốt 14/12/2026, #100).
_Avoid_: FocusBar, thanh tập trung, mini player

**Nghỉ**:
Khoảng nghỉ người dùng bật ở widget hoặc màn Tập trung: timer dừng và lưu bản ghi, app đếm ngược theo thời lượng nghỉ chọn ở Cài đặt › Tập trung (5, 10, 15, 20 hay 30 phút, mặc định 5; chốt 08/12/2026, #74, thay "5 phút" cố định), hết giờ thì báo bằng tiếng chuông và chờ người dùng bấm chạy lại. Thời gian nghỉ không thành bản ghi (chốt 05/12/2026, #17).
_Avoid_: break, Pomodoro

## Việc

**Việc**:
Một điều người dùng cần làm, ở đúng một trong bốn trạng thái: **Đã xếp** (có ngày dự định), **Drift** (chưa xong, chưa có ngày dự định), **Hoàn thành**, **Đã xoá** (nằm trong thùng rác). Trong code gọi là `task` (chốt 02/12/2026, #7). Trên giao diện luôn là "việc" (chốt 11/12/2026, #25).
_Avoid_: task (trong văn bản nghiệp vụ và trên giao diện), item (item dùng cho dữ liệu nguồn tích hợp); Kế hoạch, Backlog, Lưu trữ (như tên trạng thái)

**Hoàn thành**:
Trạng thái của việc đã xong. Xong một việc thì ngày dự định của nó thành ngày làm việc lúc bấm xong, kể cả việc của ngày đã qua hay việc trong Drift; bỏ hoàn thành thì việc về lại Đã xếp ở ngày đó (chốt 02/12/2026, #7).
_Avoid_: done, đã làm

**Thùng rác**:
Nơi giữ việc ở trạng thái Đã xoá trong 30 ngày, sau đó việc bị xoá vĩnh viễn khỏi giao diện. Khôi phục thì việc về đúng trạng thái trước khi xoá (chốt 02/12/2026, #7). Không có xoá vĩnh viễn bằng tay (chốt 02/12/2026, #12).
_Avoid_: trash, recycle bin, Lưu trữ

**Subtask**:
Một bước nhỏ bên trong một việc, có tiêu đề, trạng thái đã xong, Kế hoạch tuỳ chọn và thời gian thực tế; một cấp, không có ngày, channel hay timebox riêng. Kế hoạch của subtask không cộng vào Kế hoạch của việc. Chạy timer cho một subtask là chạy timer của việc, bản ghi gắn thêm subtask đó (chốt 04/12/2026, #17, [ADR-0021](../docs/adr/0021-subtask-co-ke-hoach-va-timer.md), thay "không có thời lượng"). Xong hết subtask không tự xong việc, xong việc không tự xong subtask (chốt 02/12/2026, #12). Trên giao diện gọi là "bước" (chốt 14/12/2026, #100).
_Avoid_: việc con, checklist

**Hoàn tác**:
Đảo ngược một thao tác gần đây của người dùng, bằng nút trên toast hoặc Ctrl+Z. Chỉ giữ trong lúc app đang chạy. Thay đổi của agent hoàn tác ở khối **Đã thay đổi**, không theo luật này (chốt 05/12/2026, #18); thay đổi do hệ thống (trôi vào Drift, thay đổi từ Google) không hoàn tác được, và thao tác mà sau đó việc đã bị hệ thống, Google hay agent đổi thì cũng không hoàn tác được (chốt 03/12/2026, #12).
_Avoid_: undo (trong văn bản nghiệp vụ), khôi phục (khôi phục là lấy lại cái đã mất: việc từ thùng rác, dữ liệu từ bản sao lưu)

**Priority**:
Mức ưu tiên của việc: Gấp, Cao, Trung bình hoặc Thấp. Mọi việc luôn có đúng một mức; việc mới có mức Trung bình, kể cả việc ghi nhanh, việc agent tạo và instance (chốt 03/12/2026, #12, thay quyết định "việc có thể chưa có mức" ngày 21/11/2026). Thuật ngữ "Priority" giữ tiếng Anh; tên bốn mức dùng tiếng Việt trên giao diện, trong code là `urgent`, `high`, `normal`, `low` (tên mức tiếng Việt chốt 20/11/2026, thay quyết định O-16 ngày 10/11/2026; `high` thay `priority` chốt 21/11/2026).
Nhãn của trường này trên giao diện là "Ưu tiên" (chip, tiêu đề menu), mã vẫn là `priority` (chốt 23/11/2026, theo design Subframe).
_Avoid_: độ ưu tiên; Urgent / Priority / Normal / Low, Khẩn cấp / Bình thường (tên mức trên giao diện)

**Channel**:
Một mảng trong đời người dùng mà việc thuộc về, ví dụ "Công ty A", "Dự án cá nhân", "Gia đình". Danh sách phẳng, không có tầng trên; mỗi việc thuộc đúng một channel. App tạo sẵn "Công việc" và "Cá nhân" (chốt 02/12/2026). Xoá một channel thì mọi việc của nó chuyển sang channel người dùng chọn; luôn còn ít nhất một channel (chốt 02/12/2026, #12). Mỗi channel có một màu riêng, chọn từ bảng 12 màu cố định; màu của việc là màu channel của nó. Channel không có loại: bỏ hai loại việc làm / việc đời sống (chốt 04/12/2026, #15, [ADR-0016](../docs/adr/0016-moi-channel-mot-mau-rieng-bo-loai-channel.md), thay quyết định "màu theo loại channel"). Trên giao diện giữ chữ "channel", một trong số ít chữ tiếng Anh được giữ (chốt 11/12/2026, #25).
_Avoid_: context, folder, dự án, mảng, kênh (trên giao diện); loại channel, việc làm / việc đời sống (đã bỏ)

**Mục tiêu**:
Điều người dùng muốn đạt được, gom các việc phục vụ nó; có thể kéo dài nhiều tuần. Mỗi mục tiêu thuộc đúng một channel; việc của nó có thể thuộc channel khác. Một việc gắn với không hoặc một mục tiêu, và người dùng luôn xem được danh sách việc của một mục tiêu. Thời gian kế hoạch và thực tế của mục tiêu là tổng của các việc gắn với nó, không nhập riêng. Có ba trạng thái: Mới tạo, Đang thực hiện, Hoàn thành; không có trạng thái "Chưa đạt" (chốt 02/12/2026). Mục tiêu không tự hoàn thành: người dùng tự bấm, hoặc agent làm khi người dùng yêu cầu hay đã dặn, kể cả khi mọi việc đã xong hay còn việc chưa xong; bấm lại thì mục tiêu mở lại (chốt 03/12/2026, #14, thay quyết định "tự hoàn thành khi mọi việc đã xong"; agent chốt 05/12/2026, #18).
_Avoid_: objective, goal, mục tiêu tuần

**Tuần bắt đầu**:
Tuần mà một mục tiêu bắt đầu được theo đuổi; nhãn trên giao diện là "Bắt đầu". Mục tiêu chỉ hiện ở màn Hôm nay và trong các tuần của tab Mục tiêu từ tuần bắt đầu trở đi. Chỉ ảnh hưởng chỗ hiện, không đổi trạng thái của mục tiêu và không chặn gắn việc (chốt 03/12/2026, #14).
_Avoid_: ngày bắt đầu, start date, hạn chót (mục tiêu không có hạn chót)

**Hạn chót**:
Lúc việc cần xong: một thời điểm (ngày và giờ), hoặc chỉ một ngày làm việc. Khác ngày dự định: ngày dự định là ngày định làm, hạn chót là lúc phải xong. Việc chưa xong có hạn chót đã qua là **quá hạn**: không tự trôi vào Drift, và hiện ké trong danh sách hôm nay, trừ khi có ngày dự định sau hôm nay (chốt 02/12/2026, #7; đổi chỗ hiện 04/12/2026, #15; ngoại lệ 04/12/2026, #51). Hạn chót có thể chỉ có ngày, không có giờ: khi đó việc thành quá hạn lúc hết ngày làm việc đó (chốt 02/12/2026, #12).
_Avoid_: due date, deadline (trong văn bản nghiệp vụ)

**Nhật ký hoạt động**:
Danh sách các thay đổi của một việc mà người dùng đọc được, ví dụ "Dời sang Thứ Hai", "Đổi thời lượng 1 giờ → 2 giờ". Chỉ thêm, không sửa, và không dùng cho đồng bộ.
_Avoid_: lịch sử thay đổi, audit log, event log

**Ngày dự định**:
Ngày làm việc mà việc đang được xếp vào. Không tự đổi khi người dùng đổi timezone.
_Avoid_: ngày bắt đầu, due date

**Drift**:
Danh sách chờ duy nhất cho những việc chưa xếp vào ngày nào: việc người dùng không "bắt" hôm nay, việc ghi nhanh, và việc chưa xong bị hoãn liên tục 4 ngày tự trôi vào (cách đếm do #7 chốt). Drift chia thành sáu ngăn. Không có số đếm việc, không có nhãn đếm ngày bị hoãn. Drift không bao giờ tự xoá việc. Trên giao diện gọi là "Lưu trữ"; "Lưu trữ" chỉ là tên hiển thị, không phải một trạng thái riêng (chốt 02/12/2026, #7; chia ngăn chốt 03/12/2026, #13; giữ tên "Lưu trữ" 11/12/2026, #25).
_Avoid_: backlog, inbox, someday, Archive

**Ngăn**:
Một phần của Drift, ghi ý định người dùng sẽ làm việc đó khi nào: Nháp, 1–2 tuần tới, Tháng tới, Quý tới, Năm tới, Một ngày nào đó. Mỗi việc trong Drift nằm ở đúng một ngăn. Ngăn không gắn với ngày nào: việc không tự chuyển ngăn theo thời gian và không có nhắc (chốt 03/12/2026, #13).
_Avoid_: bucket, folder, nhóm

**Nháp**:
Ngăn mặc định của Drift. Việc vào Drift (ghi nhanh, cho vào Drift, trôi vào Drift, việc agent tạo) đều vào Nháp, kể cả việc rời Drift rồi quay lại, trừ khi người dùng tự chọn ngăn: nút thêm của một ngăn, kéo thả vào một ngăn, chọn ngăn ở chip Ngày; agent tạo hay chuyển việc vào Drift thì đặt thẳng ngăn nó chọn (chốt 05/12/2026, #18, thay "duyệt ngăn agent đề xuất"). Khôi phục từ thùng rác thì về ngăn cũ. Việc ở Nháp không bị hỏi Keep / Let go (chốt 03/12/2026, #13).
_Avoid_: draft, inbox, chưa phân loại

**Keep / Let go**:
Hai lựa chọn cho từng việc trong Drift khi agent dọn Drift cùng người dùng (chốt 05/12/2026, #18, thay "ở Weekly Settle"). Keep giữ nguyên việc trong Drift; Let go chuyển việc vào thùng rác (chốt 02/12/2026, #7). Chỉ hỏi việc ở các ngăn ngoài Nháp, đã ở ngăn đó từ trước Thứ Hai của tuần và chưa được Keep trong 4 tuần gần đây; Keep làm việc không bị hỏi lại trong 4 tuần (chốt 03/12/2026, #13). Trên giao diện là "Giữ lại" / "Cho qua" (chốt 11/12/2026, #25).
_Avoid_: lưu trữ, bỏ qua; Keep / Let go, Bỏ đi, Buông (trên giao diện)

**Việc dở**:
Việc Đã xếp, chưa xong, có ngày dự định trước hôm nay. Không phải trạng thái riêng: hệ thống không tự đổi ngày dự định của nó (chốt 02/12/2026, #7, thay Rollover). Việc dở **hiện ké** trong danh sách hôm nay (chốt 04/12/2026, #15).
_Avoid_: Rollover, carry-over, việc trễ, việc quá hạn (quá hạn chỉ dùng cho hạn chót)

**Danh sách hôm nay**:
Danh sách việc ở màn Hôm nay: việc có ngày dự định hôm nay, cộng các việc hiện ké. Không có khu riêng cho việc dở (chốt 04/12/2026, #15, [ADR-0015](../docs/adr/0015-viec-do-va-viec-toi-han-hien-ke-trong-danh-sach-hom-nay.md), thay khu **Cần xử lý** của #7).
_Avoid_: Cần xử lý (đã bỏ), inbox, overdue, việc tồn

**Hiện ké**:
Cách một việc dở, hoặc một việc chưa xong có hạn chót hôm nay hay đã qua mà chưa xếp vào hôm nay (**việc tới hạn**), nằm trong danh sách hôm nay mà ngày dự định hay ngăn Drift của nó giữ nguyên. Việc tới hạn có ngày dự định sau hôm nay thì không hiện ké (chốt 04/12/2026, #51). Người dùng làm việc với nó ngay trên danh sách thì nó được **xếp ngầm** vào hôm nay (chốt 04/12/2026, #15, ADR-0015).
_Avoid_: Rollover, carry-over, tự dời

**Số ngày bị hoãn**:
Số ngày nằm trong lịch làm việc, tính cả ngày dự định, mà một việc dở đã trải qua tính tới hôm nay. Đếm lại từ đầu mỗi khi người dùng đổi ngày dự định; đếm theo ngày tháng, không phụ thuộc người dùng có mở app hay không. Chỉ dùng nội bộ, không hiện thành nhãn "Dời n ngày" (chốt 02/12/2026, #7).
_Avoid_: rolloverCount, số lần rollover, ngày dự định đầu tiên

**Trôi vào Drift**:
Hệ thống tự chuyển một việc dở vào Nháp của Drift khi hết ngày thứ 4 của số ngày bị hoãn; ví dụ việc xếp Thứ Hai, hết Thứ Năm chưa xong thì sáng Thứ Sáu đã nằm trong Drift. Không áp dụng cho việc có hạn chót đã qua và cho instance. Chỉ dựa vào số ngày bị hoãn, không miễn cho việc vừa có hoạt động. Việc chỉ trôi lúc sang ngày mới (00:00). Không có thông báo; nhật ký hoạt động ghi "Trôi vào Lưu trữ" với thời điểm lẽ ra việc trôi, dù app có chạy lúc đó hay không, nhưng không sớm hơn lần chạy trước của bước trôi (chốt 02/12/2026, #7; chốt thêm 03/12/2026, #13, #35).
_Avoid_: tự lưu trữ, stale, archive

**Series**:
Quy tắc lặp của một việc lặp lại, sinh ra các instance theo lịch. Bật lặp trên một việc thì việc đó thành lần đầu tiên và thuộc tính của nó thành mẫu cho các lần sau. Series không có điều kiện kết thúc; đã dừng lặp thì không bật lại được, bật lặp trên một lần của series đã dừng là tạo series mới (chốt 02/12/2026, #12). Giao diện không gọi tên series mà nói bằng chữ "lặp": "Lặp lại", "Dừng lặp", "việc lặp đã dừng" (chốt 11/12/2026, #25).
_Avoid_: việc gốc, mẫu lặp; "series" (trên giao diện)

**Instance**:
Một task cụ thể do series sinh ra cho một ngày làm việc. Ngày mà quy tắc lặp sinh ra nó gọi là **ngày gốc**; ngày gốc không đổi khi instance bị dời. Trên giao diện tiếng Việt gọi là **lần** ("lần kế tiếp", "Mở lần cuối", "Cập nhật mọi lần chưa xong theo việc này") (chốt 10/11/2026, O-17 brief G03). Giao diện không còn giữ chữ "series" như O-17 (chốt 11/12/2026, #25, xem **Series**).
Instance được xếp thẳng vào ngày gốc. Instance chưa xong là việc dở cho tới khi lần kế tiếp của series tới ngày gốc (lần kế tiếp tính theo ngày của quy tắc lặp, kể cả ngày đã "Bỏ lần này", #115); từ đó lần cũ là **lần bỏ lỡ**: nằm lại ở ngày của nó, không hiện trong danh sách hôm nay, không bao giờ vào Drift (chốt 02/12/2026, #7).
Instance không bao giờ vào Drift, dù bằng đường nào; thay vào đó là **bỏ lần này**, tức xoá instance và biến ngày gốc thành ngày ngoại lệ. Instance đã sửa riêng hay đã dời mà ngày gốc không còn khớp quy tắc mới của series thì **tách khỏi series** thành việc thường, và ngày gốc đó thành ngày ngoại lệ (chốt 03/12/2026, #12).
_Avoid_: bản sao, occurrence, "instance" (trên giao diện)

**Lần dự kiến**:
Lần của series ở xa hơn 14 ngày tới, chưa được sinh thành việc: suy ra lúc vẽ, không lưu, nhưng hiện giống hệt lần đã sinh và tính vào tổng của ngày. Thao tác lên nó thì app sinh ngay lần đó thành việc (chốt 02/12/2026, #12; sửa 04/12/2026, #16, thay "chỉ hiện mờ, không thao tác được").
_Avoid_: projection, instance ảo

**Ngày ngoại lệ**:
Ngày gốc mà người dùng đã bỏ khỏi series (bằng cách xoá instance của ngày đó); series không bao giờ sinh lại instance cho ngày ngoại lệ.
_Avoid_: bia mộ, skip date

## Lịch

**Timebox**:
Khoảng giờ người dùng dành cho một việc trên lịch; được lưu như một thời điểm tuyệt đối và có thể đồng bộ thành sự kiện trên lịch ngoài. Timebox chưa diễn ra luôn nằm trong ngày dự định của việc: kéo timebox sang ngày khác là dời việc. Khi việc đổi ngày dự định hoặc trôi vào Drift, timebox chưa diễn ra bị gỡ (kèm sự kiện đã đồng bộ), timebox đã qua giữ lại làm dấu vết (chốt 02/12/2026, #7; chốt thêm 04/12/2026, #16). Khi nói chung chung, "timebox" là **timebox đã đặt**. Trên giao diện gọi là "khung giờ"; tài liệu và code vẫn dùng "timebox" (chốt 11/12/2026, #25).
_Avoid_: block (trong văn bản nghiệp vụ), lịch hẹn; "timebox" (trên giao diện)

**Timebox đã đặt**:
Timebox có giờ do người dùng chọn: kéo thả trên lịch, kéo một khoảng giờ, chip Ngày kèm giờ, bấm ▶, lập lịch cứng, hay agent đặt (chốt 05/12/2026, #18, thay "duyệt đề xuất của agent"). Được lưu, ghi lên lịch Snow Rise trên Google và tính là giờ bận. Trên lịch vẽ nền đặc màu channel (chốt 04/12/2026, #16).
_Avoid_: timebox đã set, timebox chốt

**Timebox tạm**:
Giờ app gợi ý cho một việc chưa có timebox đã đặt: các việc chưa xong của một ngày xếp nối đuôi nhau theo thứ tự danh sách, mỗi khối dài bằng thời lượng dự kiến, né timebox đã đặt và giờ bận, trong giờ làm; hôm nay xếp từ bây giờ, ngày tương lai từ đầu giờ làm, ngày đã qua không có. Chỉ suy ra lúc vẽ, không lưu, không ghi lên Google, không phải giờ bận; chỉ hiện trên lịch, nền mờ chấm chấm. Kéo nó đi hoặc bấm ▶ thì nó thành timebox đã đặt (chốt 04/12/2026, #16, [ADR-0018](../docs/adr/0018-timebox-tam-la-hang-suy-ra-khong-luu.md)).
_Avoid_: nháp, draft (trùng ngăn Nháp của Drift), timebox gợi ý

**Lập lịch cứng**:
Tuỳ chọn của series: mỗi instance sinh ra kèm một timebox vào một giờ cố định ở ngày gốc, kể cả khi trùng giờ bận (chốt 02/12/2026, #12).
_Avoid_: hard schedule

**Sự kiện ngoài**:
Một sự kiện trên lịch Google mà người dùng chọn hiển thị, được app giữ bản sao để xem, nhắc và tránh khi lập kế hoạch. Không phải dữ liệu của hồ sơ: không nằm trong file xuất, mất khi ngắt kết nối (chốt 02/12/2026, #11).
_Avoid_: lịch hẹn, việc (khi nói về sự kiện Google)

**Lịch Snow Rise**:
Lịch phụ tên "Snow Rise" do app tạo trên tài khoản Google đã kết nối, chỗ duy nhất app ghi timebox đã đặt (chốt 02/12/2026, #11, [ADR-0003](../docs/adr/0003-ket-noi-google-calendar-tren-may-lich-rieng.md)). Ngắt kết nối thì app xoá lịch này trên Google; kết nối lại thì app tạo lịch mới (chốt 05/12/2026, #19).
_Avoid_: lịch đích, lịch timebox

**Lỗi kết nối**:
Trạng thái của kết nối Google Calendar khi Google từ chối quyền truy cập (token chết, quyền bị thu hồi), hoặc khi người dùng không cấp đủ ba quyền lúc kết nối. App ngừng kéo và đẩy cho tới khi người dùng kết nối lại; bản sao sự kiện ngoài vẫn hiện, timebox đổi trong lúc đó chờ được đẩy. Mất mạng, Google lỗi tạm thời hay hết hạn mức không phải lỗi kết nối: app bỏ qua lượt đó, không báo (chốt 05/12/2026, #19).
_Avoid_: mất đồng bộ, offline (khi nói về token chết)

**Chưa đồng bộ**:
Timebox đã đổi mà chưa đẩy được lên lịch Snow Rise: đang offline, Google lỗi tạm thời, hoặc lỗi kết nối. Có mạng thì app đẩy ngay sau mỗi thay đổi, nên chỉ timebox không đẩy được mới chưa đồng bộ. Trên lịch, khối timebox hiện nút ↻ để đồng bộ lại (chốt 05/12/2026, #19).
_Avoid_: cần đẩy (tên cờ trong dữ liệu, không dùng trên giao diện), chưa sync

**Timebox liên kết sự kiện**:
Timebox gắn với một sự kiện có sẵn trên lịch ngoài (ví dụ cuộc họp được kéo vào thành việc); đi theo sự kiện gốc và không bao giờ tạo sự kiện mới. Để sau 1.0 (chốt 02/12/2026, #11).

## Hồ sơ & cài đặt

**Hồ sơ**:
Người dùng của Snow Rise trên một máy, chủ của toàn bộ dữ liệu trong app. Bản 1.0 mỗi máy có đúng một hồ sơ, chưa gắn với tài khoản nào (chốt 02/12/2026).
_Avoid_: tài khoản, user, workspace (khi nói về bản 1.0)

**Onboarding**:
Chuỗi năm màn ở lần mở app đầu tiên trên máy, khi chưa có hồ sơ: Splash, Giới thiệu, Chọn giờ làm việc, Kết nối lịch, Kết nối agent (tên màn đặt theo mục đích, #76). Hồ sơ chỉ được tạo khi người dùng đi hết, bấm Xong hoặc Tiếp tục ở màn Kết nối agent; thoát hẳn giữa chừng thì lần sau làm lại (chốt 08/12/2026, #22, [ADR-0029](../docs/adr/0029-onboarding-nam-man-ho-so-tao-khi-xong.md)).
_Avoid_: thiết lập lần đầu, hướng dẫn, wizard

**Cài đặt của hồ sơ**:
Lựa chọn đi theo người dùng và sẽ được đồng bộ khi có cloud, ví dụ timezone, lịch làm việc.
_Avoid_: preferences, tuỳ chọn chung

**Cài đặt của máy**:
Lựa chọn chỉ thuộc một thiết bị và không bao giờ đồng bộ, ví dụ phím tắt toàn cục, tự khởi động, vị trí cửa sổ và widget.
_Avoid_: cài đặt local, cài đặt hệ thống

## Dữ liệu

**Bản sao lưu**:
Bản chụp toàn bộ dữ liệu của hồ sơ mà app tự ghi mỗi ngày vào thư mục sao lưu, để lấy lại khi đổi máy, khi DB hỏng, hay khi dữ liệu bị sửa sai và vài ngày sau mới phát hiện. Cùng định dạng với file xuất; khôi phục một bản sao lưu là nhập nó, thay thế toàn bộ. Bật sẵn từ lần mở app đầu tiên với một thư mục mặc định; người dùng chỉ thấy nó khi có lỗi. Mỗi ngày lịch tối đa một bản tự động, không làm bù ngày không mở app; app cũng sao lưu ngay trước mỗi lần nhập. Giữ 7 bản mới nhất, không tính theo ngày lịch, nên mất tối đa khoảng một ngày và quay về được một tuần (chốt 08/12/2026, #23).
_Avoid_: backup (trong văn bản nghiệp vụ), snapshot, bản sao trước migration (bản sao đó là việc nội bộ của app, CLD-12)

**Khôi phục**:
Lấy lại cái đã mất: một việc từ thùng rác về đúng trạng thái trước khi xoá, hoặc toàn bộ dữ liệu của hồ sơ từ một bản sao lưu. Khác Hoàn tác, vốn đảo một thao tác vừa làm (chốt 08/12/2026, #23, thay "khôi phục chỉ dùng cho thùng rác").
_Avoid_: restore, rollback, Hoàn tác

## Chạy trên Windows

**Thêm việc nhanh**:
Cửa sổ riêng mở bằng phím tắt toàn cục hay menu khay, để ghi một việc vào Drift mà không mở cửa sổ app. Luôn hiện giữa màn hình; bấm ra ngoài thì đóng mà vẫn giữ nội dung đang viết cho lần mở sau (chốt 05/12/2026, #20).
_Avoid_: quick capture, ô ghi nhanh

**Splash**:
Màn hiện khi app khởi động có mở cửa sổ, kéo dài đúng thời gian app tải: logo bông tuyết chạy lặp, chữ "Snow Rise" và một tip ngẫu nhiên. Tự chạy cùng Windows thì không có cửa sổ nên không có splash (chốt 08/12/2026, #22).
_Avoid_: màn chờ, loading screen

**Chạy nền**:
Trạng thái cửa sổ app đã ẩn xuống khay mà app vẫn chạy: timer, bước trôi, lịch chạy và nhắc vẫn hoạt động. Đóng cửa sổ là chạy nền, không phải thoát (chốt 05/12/2026, #20).
_Avoid_: thu nhỏ (thu nhỏ là nút –, cửa sổ vẫn có nút trên taskbar)

**Thoát hẳn**:
Tắt tiến trình app, chỉ làm được từ mục Thoát ở menu khay, không hỏi lại. Sau khi thoát hẳn, phím tắt toàn cục, toast và lịch chạy không còn tác dụng (chốt 05/12/2026, #20).
_Avoid_: đóng app (đóng là ẩn xuống khay)

## Thông báo

**Thông báo Windows**:
Thông báo của hệ thống hiện ở góc màn hình rồi vào Trung tâm thông báo; app dùng nó khi cửa sổ app không có focus. Chỉ gửi được khi app đang chạy, và chỉ nhận bấm khi còn trên màn hình (chốt 05/12/2026, #21).
_Avoid_: notification, push

**Toast**:
Ô báo ngắn hiện trong cửa sổ app khoảng 6 giây, dùng thay thông báo Windows khi người dùng đang ở trong app (chốt 05/12/2026, #21).
_Avoid_: thông báo (khi nói về ô báo trong app), snackbar

**Việc tới giờ**:
Loại nhắc trước giờ bắt đầu của một timebox đã đặt, cho việc chưa xong. Không nhắc timebox tạm, không nhắc khi đang có timer chạy (chốt 05/12/2026, #21).
_Avoid_: nhắc hạn chót, nhắc việc (khi nói chung chung)

**Nhắc đầu ngày**:
Lời nhắc bắt đầu ngày, vào mỗi ngày làm việc, ở giờ lập kế hoạch người dùng chọn (mặc định 07:00), không tính theo giờ làm (chốt 05/12/2026, #21; giờ đổi 08/12/2026, #76).
_Avoid_: Morning Rise, nhắc nhịp

**Nhắc cuối ngày**:
Lời nhắc tổng kết ngày, trước giờ kết thúc của giờ làm; chỉ nhắc khi hôm đó có dữ liệu để tổng kết. Bấm vào thì agent tổng kết cùng người dùng (chốt 05/12/2026, #21).
_Avoid_: Snow Path, nhắc nhịp

**Nhắc cuối tuần**:
Lời nhắc tổng kết tuần vừa rồi rồi lên kế hoạch tuần mới, vào Thứ Sáu, Thứ Bảy hoặc Chủ Nhật; chỉ nhắc khi tuần đó có dữ liệu để tổng kết (chốt 05/12/2026, #21).
_Avoid_: Weekly Settle, nhắc nhịp

## AI

**Trợ lý AI**:
Agent chạy trên máy người dùng mà app kết nối tới (bản 1.0 chỉ hỗ trợ Claude Code). Agent đọc và ghi dữ liệu qua MCP local, ghi thẳng không cần duyệt; người dùng xem lại và hoàn tác ở khối Đã thay đổi. Agent không xoá vĩnh viễn, không xoá channel, không đổi Cài đặt hay kết nối, trừ lịch chạy và ghi nhớ của chính nó; MCP local không có tool cho những việc này (chốt 05/12/2026, #18, thay "agent chỉ đề xuất, người dùng duyệt rồi app mới áp dụng"; không có tool: chốt 10/12/2026, #24). Trên giao diện gọi là "agent" (tab Agent), không có tên riêng; agent tự xưng "mình" và gọi người dùng là "bạn", khác giọng không xưng của phần còn lại của giao diện (chốt 11/12/2026, #25).
_Avoid_: Sunny hay mọi tên riêng (trên giao diện 1.0), tên chứa "Claude", LLM của app, Planning Agent

**MCP local**:
Bộ công cụ app mở trên chính máy người dùng để agent đọc dữ liệu và thao tác trong app. Chỉ lượt do app chạy được dùng; Claude Code hay Claude Desktop mà người dùng mở bên ngoài app không gọi được (chốt 08/12/2026, #24).
_Avoid_: API AI, plugin

**Harness**:
Hướng dẫn app đưa cho agent ở mỗi lượt: cách dùng tool và cách giúp người dùng lập kế hoạch ngày, dời việc chưa xong, dọn Drift, tổng kết tuần. Nằm trong app, không phát hành thành plugin (chốt 05/12/2026, #18).
_Avoid_: prompt hệ thống, plugin

**Cuộc trò chuyện**:
Một chuỗi tin nhắn giữa người dùng và agent trong tab Agent, kèm các khối Đã thay đổi của nó. Lưu cho tới khi người dùng xoá; mở lại cuộc cũ thì nói tiếp được (chốt 05/12/2026, #18).
_Avoid_: session, chat, phiên

**Lượt**:
Một lần agent chạy để trả lời một tin nhắn của người dùng hoặc một lần tới giờ của lịch chạy (chốt 05/12/2026, #18).
_Avoid_: run, turn

**Đã thay đổi**:
Khối cuối một lượt có ghi dữ liệu, liệt kê từng thay đổi agent đã làm; mỗi dòng có Hoàn tác, cả khối có Hoàn tác cả lượt. Lưu cùng cuộc trò chuyện; một dòng hoàn tác được cho tới khi việc đó bị đổi tiếp (chốt 05/12/2026, #18).
_Avoid_: thẻ duyệt, diff, change log

**Ghi nhớ**:
Ghi chú văn bản ngắn về thói quen của người dùng, do agent tự viết từ dữ liệu app đã có (bản ghi thời gian, nhật ký hoạt động, timebox, việc bị dời) và đọc ở mỗi lượt. Lưu trong DB của app; người dùng xem, sửa, xoá được (chốt 05/12/2026, #18).
_Avoid_: memory, hồ sơ thói quen

**Lịch chạy**:
Một lịch lặp (giờ trong ngày, các thứ trong tuần) kèm lời nhắn gửi agent. Agent đề xuất, lịch chỉ được tạo hay sửa khi người dùng bấm nút trên khối đề xuất (chốt 10/12/2026, #24, thay "do agent tạo khi người dùng đồng ý"). Tới giờ mà app đang chạy thì agent chạy một lượt trong một cuộc trò chuyện mới; lỡ giờ thì bỏ qua, không chạy bù (chốt 05/12/2026, #18).
_Avoid_: cron, cronjob, nhắc nhịp

## Đã bỏ

Thuật ngữ và quy tắc đã bỏ. `scripts/check-docs.py` báo lỗi khi chúng còn trong `docs/product/` hay `context/`, trừ chỗ nói rõ là đã thay hoặc đã bỏ (trong 40 ký tự ngay trước có "thay", "bỏ", "không còn", "không có", "trước" hay "ban đầu").

**Mốc đầu ngày**:
Bỏ ngày 04/12/2026 ([ADR-0017](../docs/adr/0017-bo-moc-dau-ngay-ngay-lam-viec-la-ngay-lich.md)). Ngày làm việc là ngày lịch 00:00–24:00; lịch làm việc có giờ làm.

**Giờ làm mặc định**:
Bỏ ngày 08/12/2026 (#74). Bản 1.0 chỉ có một giờ làm áp cho mọi ngày, nên không còn "mặc định" đối lập với giờ riêng; gọi là **giờ làm** (glossary **Lịch làm việc**). Giờ làm riêng từng ngày là việc sau 1.0.

**Đang lọc · Bỏ lọc**:
Dòng báo đang lọc dưới header, bỏ ngày 04/12/2026 (#16). Mỗi bộ lọc là một nút `#Cá nhân +2 ×`, bấm × để bỏ lọc (FR-BL-14).

**Tập trung toàn màn hình**:
Bỏ ngày 04/12/2026 (#17). Màn Tập trung nằm trong cửa sổ app, thanh trái thu gọn, không có nút thoát; Esc về màn trước (FR-TT-03, 04).

**Che cả taskbar**:
Cách mở màn Tập trung cũ, bỏ ngày 04/12/2026 (#17). Xem **Tập trung toàn màn hình**.

**Thu nhỏ chế độ tập trung**:
Bỏ ngày 05/12/2026 (#17). Widget nổi tự hiện khi có timer chạy mà cửa sổ app mất focus, ở bất kỳ màn nào (FR-TT-27).

**Nhịp**:
Khoảnh khắc có dẫn dắt (Morning Rise, Snow Path, Weekly Settle), bỏ khỏi bản 1.0 ngày 05/12/2026 (#18, [ADR-0023](../docs/adr/0023-bo-ba-nhip-o-1-0-agent-la-khung-tro-chuyen.md)); là ý tưởng sau 1.0. Tab Agent là khung trò chuyện tự do; agent giúp lập kế hoạch ngày, dời việc, dọn Drift, tổng kết tuần khi người dùng nhờ hoặc khi tới một **Lịch chạy** (FR-AG-06, FR-AG-49). **Nhắc đầu ngày**, **Nhắc cuối ngày**, **Nhắc cuối tuần** chỉ là thông báo, không phải nhịp: không có bước, không có thẻ (#21). Dấu mỗi phút của timer gọi là mốc "còn chạy" (FR-TT-19).

**Morning Rise**:
Nhịp lập kế hoạch đầu ngày, bỏ ở 1.0 (#18, ADR-0023). Xem **Nhịp**.

**Snow Path**:
Nhịp cuối ngày, bỏ ở 1.0 (#18, ADR-0023). Xem **Nhịp**.

**Weekly Settle**:
Nhịp cuối tuần, bỏ ở 1.0 (#18, ADR-0023). Keep / Let go và xếp Nháp vào ngăn thành việc agent làm khi dọn Drift (FR-DRIFT-30 đến 33).

**Let it snow**:
Nút duyệt thẻ dời việc của Snow Path, bỏ cùng ba nhịp ngày 05/12/2026 (#18, ADR-0023).

**Thẻ duyệt**:
Thẻ agent đề xuất để người dùng duyệt rồi app mới áp dụng, bỏ ngày 05/12/2026 (#18, [ADR-0025](../docs/adr/0025-agent-ghi-thang-hoan-tac-bang-khoi-da-thay-doi.md)). Agent ghi thẳng; xem lại và hoàn tác ở khối **Đã thay đổi** (FR-AG-26, FR-AG-29 đến 34). Chỗ "duyệt" duy nhất là tool hỏi (FR-AG-35).

**Duyệt thẻ**:
Xem **Thẻ duyệt**.

**Mốc đời sống**:
Việc đời sống giữ chỗ trước ở Weekly Settle, bỏ cùng ba nhịp ngày 05/12/2026 (#18, ADR-0023).

**Bản ghi theo ngày**:
Bản ghi điểm cân bằng và suy ngẫm của ngày, bỏ cùng ba nhịp ngày 05/12/2026 (#18, ADR-0023).

**Bản ghi theo tuần**:
Bản ghi điểm cân bằng 1–5 và suy ngẫm của Weekly Settle, bỏ cùng ba nhịp ngày 05/12/2026 (#18, ADR-0023).
