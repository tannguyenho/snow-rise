# Nghiên cứu concept hình ảnh Snow Rise trên Pinterest

- **Nguồn:** Pinterest (pinterest.com), xem bằng tài khoản đã đăng nhập, chỉ xem, không lưu pin.
- **Ngày lấy:** 02/12/2026.
- **Truy vấn đã dùng:** `calm planner app ui`, `sunrise gradient ui`, `sun arc timeline ui`, `day timeline circular ui`, `snow landscape illustration minimal`, `winter morning illustration flat sunrise`, `footprints in snow illustration`, `rolling hills illustration pastel minimal`, `japanese minimal illustration snow`, `cozy app illustration warm`, `breathing exercise app ui`, `snowflake logo minimal arrows`, `orange snowflake logo`, `windows 11 mica app design`, `desktop widget design minimal calendar`, `weekly review app ui minimal`, `mountain chart data visualization week`, `mindful daily planner desktop app ui`, `alpenglow illustration pink snow mountain`, `warm minimal app ui cream orange`, `glassmorphism warm gradient widget`, `risograph grain sunrise illustration`, `falling snow app ui animation`.

> Đây là tài liệu tham khảo, không phải quyết định. Hướng hình ảnh chính thức sẽ chốt ở `design/VISUAL-DIRECTION.md`.

**Cách đọc:** "Người đăng" là tài khoản Pinterest đã ghim, không chắc là tác giả. "Nguồn" là link gốc của pin, nếu pin có. Mã màu là ước lượng bằng mắt từ ảnh thu nhỏ. Mô tả hình là lời của người viết, không chép từ pin.

---

## 1. Tóm tắt

1. Pinterest có rất nhiều tranh **phong cảnh tuyết phẳng với trời bình minh hồng–đào**. Đây là chất liệu sẵn cho Snow Path, Seven Hills và Morning Rise. Bảng màu này trùng tự nhiên với Alpenglow (hồng) và Gold (vàng) của app.
2. Có những mẫu UI đã vẽ gần đúng **Sun Arc**: thẻ kính có cung trắng và chấm mặt trời, dial bán nguyệt. Ý tưởng cung mặt trời dựng được bằng một SVG đơn giản.
3. App "calm / wellness" trên Dribbble rất giống nhau: nền xám ấm, thẻ trắng bo tròn, một minh hoạ mặt trời nhỏ. Dễ làm theo nhưng khó khác biệt. Nhiều mẫu còn lẫn điểm thưởng, mascot và streak, là thứ Snow Rise tránh.
4. Hai hướng đáng thử tiếp: **(B) Tranh phẳng phong cảnh tuyết** làm lớp "thế giới", kết hợp **(A) Kính bình minh** làm lớp UI và widget trên Windows. Lấy độ tiết chế của **(C) Japanese minimal** để giữ ít chữ và nhiều khoảng trống.
5. Logo: mẫu **mũi tên chữ V hội tụ vào tâm** có thật trên Pinterest và rất gần ý "sáu mũi tên thành bông tuyết". Nên kiểm tra kỹ để không trùng với logo có sẵn.

---

## 2. Các hướng concept

### A. Sunrise Glass: gradient bình minh trên kính mờ

**Mô tả.** Nền là dải trời bình minh: tím nhạt, sang hồng đào, sang cam. Lớp UI là thẻ kính mờ, viền sáng mảnh, bo góc lớn. Mặt trời là một chấm phát sáng. Hợp tự nhiên với Mica và Acrylic của Windows 11.

**Palette gợi ý.**

| Vai trò | Hex |
|---|---|
| Cam brand | `#FF7A3D` |
| Đào | `#FFB36B` |
| Hồng phớt | `#F6C9B8` |
| Tím hoàng hôn | `#B9A7E0` |
| Đêm (dark mode) | `#2B2440` |
| Kính | trắng, độ đục 55–70% |

**Kiểu chữ.** Sans hình học, bo mềm, nét mảnh ở cỡ lớn. Ví dụ Inter, Manrope, hoặc Segoe UI Variable cho cảm giác Windows. Con số giờ to, nét mảnh.

**Minh hoạ, shape.** Gần như không có minh hoạ. Hình chính là cung, vòng tròn, quầng sáng. Thẻ bo góc 20–28 px.

**Chuyển động.** Gradient trời trôi chậm theo giờ thật. Quầng sáng mặt trời "thở". Thẻ kính mờ dần khi xuất hiện.

**Hợp với 4 nghi thức.** Rất hợp Sun Arc và widget. Hợp Morning Rise (vòng thở là quầng sáng). Yếu với Snow Path và Seven Hills vì hai màn này cần tranh.

**Rủi ro.**
- Gradient bình minh là trend chung của app thời tiết. Dễ bị nhìn như app thời tiết.
- Chữ trên gradient dễ thiếu tương phản.
- Mica chỉ có trên Windows 11. Windows 10 cần phương án nền đặc.
- Kính đè lên kính dễ rối và nặng GPU khi blur nhiều lớp.

**Pin tham khảo.**
- Thẻ "Dawn": kính, gradient tím sang cam, cung trắng và chấm sáng ở đầu cung. Gần nhất với Sun Arc dạng widget. https://www.pinterest.com/pin/609182287136105429/ (người đăng: designer marvan; nguồn: kênh Telegram t.me/desig_010)
- Màn thời tiết 29°: nền vàng cam đổ dần, có dial cung mặt trời với giờ mọc và lặn. https://www.pinterest.com/pin/1098174690415330857/ (người đăng: Cortes Agustin)
- Golden Hour Tracking App: app theo dõi giờ vàng, tông cam trên nền tối. https://www.pinterest.com/pin/885309239278430982/ (nguồn: Dribbble, Sheikh Nazmul)
- "Focus Create Elevate": bộ widget kính trên nền gradient xanh, hồng, cam. https://www.pinterest.com/pin/140315344637769511/ (người đăng: Cheng Rang)
- Bảng màu hoàng hôn: các vòng tròn cam, vàng, kem. https://www.pinterest.com/pin/764626843024747490/ (người đăng: SPARK)
- Poster "Sunrise Glow": gradient hồng cam với thanh pill mờ. https://www.pinterest.com/pin/968836938587206623/ (người đăng: designali)

---

### B. Snowscape Flat: tranh phẳng phong cảnh tuyết

**Mô tả.** Tranh vector phẳng: đồi tuyết lượn, bóng tuyết màu tím lavender, trời hồng đào, một căn nhà nhỏ có cửa sổ sáng. Mỗi màn là một "cảnh" trong cùng một thế giới. Có biến thể sáng, chiều và đêm.

**Palette gợi ý.**

| Vai trò | Hex |
|---|---|
| Tuyết | `#F7F4F2` |
| Bóng tuyết | `#C9C3E6` |
| Trời phớt hồng | `#F9D3C4` |
| Alpenglow (việc làm) | `#F2A7B5` |
| Gold (đời sống) | `#F5C26B` |
| Cam brand | `#FF7A3D` |
| Mực đêm | `#2E3350` |

**Kiểu chữ.** Sans tròn, thân thiện nhưng không trẻ con. Ví dụ Nunito Sans, DM Sans. Hoặc ghép một serif mềm cho tiêu đề.

**Minh hoạ, shape.** Lớp đồi chồng nhau, mép cong mượt. Cây thông tam giác, nhà khối đơn giản. Không viền đen.

**Chuyển động.** Tuyết rơi chậm (parallax 2–3 lớp). Ánh trời đổi theo giờ. "Let it snow": tuyết phủ dần lên cảnh.

**Hợp với 4 nghi thức.** Rất hợp Snow Path (dấu chân dẫn về nhà), Seven Hills (bảy ngọn đồi) và Snow Day. Hợp Morning Rise (bông tuyết rơi). Sun Arc đặt được lên bầu trời của cảnh.

**Rủi ro.**
- Dễ trông như hình nền điện thoại hoặc vector stock.
- Cần người vẽ minh hoạ hoặc bộ asset riêng. Giữ đồng bộ nhiều cảnh tốn công.
- Đẩy quá tay thành dễ thương thì mất vẻ "người lớn bình tĩnh".

**Pin tham khảo.**
- Trời hồng đào, đồi tuyết lavender, nhà nhỏ, thông. Bảng màu sát Alpenglow nhất. https://www.pinterest.com/pin/355573333088771617/ (người đăng: XP)
- "Снежные деньки": đồi tuyết tròn chồng lớp, trăng, thông. https://www.pinterest.com/pin/1073967842402304326/ (người đăng: Cepwer Design)
- "Good morning": nền kem, các vòng cung cam đồng tâm như mặt trời mọc, nhà nhỏ, đồi xanh ngọc. Gần màu brand nhất. https://www.pinterest.com/pin/1094445146959654404/ (người đăng: BrightJoy)
- Cùng một cảnh tuyết vào lúc bình minh, hoàng hôn và đêm. Gợi ý cho cảnh đổi theo giờ. https://www.pinterest.com/pin/716776096937794351/ (nguồn: Freepik)
- Đồi pastel đào và tím, nhà nhỏ, mặt trời. https://www.pinterest.com/pin/1118722363703614783/ (người đăng: 4K Phone Wallpapers)
- Poster "Снегопад": nền vàng cam, căn nhà nhỏ trong tuyết rơi. Cho thấy cam brand vẫn đi được với tuyết. https://www.pinterest.com/pin/635429828711606508/ (người đăng: olinposter)

---

### C. Japanese Minimal: khoảng trống và một điểm nhấn

**Mô tả.** Rất nhiều khoảng trắng. Cảnh tuyết mờ, xám nhạt, chỉ có một hình nhỏ (người, nhà, dấu chân). Có đúng một màu nhấn: cam đỏ son. Kiểu poster của Ryo Takemasa, Taku Bannai.

**Palette gợi ý.**

| Vai trò | Hex |
|---|---|
| Giấy | `#F4F1EA` |
| Tuyết | `#FFFFFF` |
| Sương | `#C9CDD2` |
| Mực | `#2F3A45` |
| Nhấn (cam son) | `#E8642C` |

**Kiểu chữ.** Serif thanh cho tiêu đề (ví dụ Noto Serif, Fraunces ở độ đậm nhẹ). Sans nhỏ, giãn chữ rộng cho nhãn.

**Minh hoạ, shape.** Rất ít hình. Bố cục lệch, hình nhỏ đặt ở một góc. Đường thẳng mảnh.

**Chuyển động.** Gần như tĩnh. Chỉ fade rất chậm và tuyết rơi thưa.

**Hợp với 4 nghi thức.** Hợp nhất với nguyên tắc "ít chữ, ít lựa chọn". Hợp Morning Rise và Snow Path (một hàng dấu chân trên nền trắng). Seven Hills làm được bằng đường đồi mảnh. Sun Arc là một nét cung mảnh với chấm cam.

**Rủi ro.**
- Dễ lạnh, cô đơn, thiếu ấm. Trái với "ngôi nhà ấm là đời sống".
- Cam chỉ được dùng rất ít nên brand khó nổi.
- Tránh biểu tượng văn hoá (cổng torii, chữ Nhật) để không bị đọc là app Nhật.

**Pin tham khảo.**
- Poster "小寒": rừng thông tuyết, một hình người nhỏ màu cam, chữ dọc. Cách dùng một điểm cam rất rõ. https://www.pinterest.com/pin/721561171573294329/ (người đăng: Wuyibeiyou)
- Taku Bannai: cánh đồng tuyết xám mờ, một người nhỏ, gần như trống. https://www.pinterest.com/pin/336503403379082791/ (nguồn: bannaitaku.jp)
- SQUET, Ryo Takemasa: bìa tạp chí, thông, đường tàu trong tuyết, xanh lam và trắng. https://www.pinterest.com/pin/1026820783815756724/ (nguồn: Tokyo Illustrators Society)
- Dấu chân lượn trên nền kem, người nhỏ ở cuối đường. https://www.pinterest.com/pin/429953095658026569/ (người đăng: bambara heloise)
- Dấu chân dẫn vào rừng thông, nền giấy be. https://www.pinterest.com/pin/1131107262700392636/ (người đăng: Purple Parlo)

---

### D. Paper & Grain: giấy, hạt nhiễu, ấm

**Mô tả.** Minh hoạ có hạt nhiễu kiểu risograph hoặc giấy cắt lớp. Nền ivory. Cam cháy, mơ, hồng đất. Cảm giác như sổ tay giấy, ấm và thủ công.

**Palette gợi ý.**

| Vai trò | Hex |
|---|---|
| Ivory | `#FBF6EE` |
| Cát | `#EADFCF` |
| Cam cháy | `#E8622A` |
| Mơ | `#F6A04D` |
| Hồng đất | `#E9A1A8` |
| Mực nâu | `#3B2F2A` |

**Kiểu chữ.** Serif ấm cho tiêu đề (ví dụ Fraunces, Recoleta). Sans gọn cho nội dung.

**Minh hoạ, shape.** Lớp giấy chồng có bóng nhẹ. Hạt nhiễu phủ lên mảng màu. Viền không đều.

**Chuyển động.** Lớp giấy trượt nhẹ (parallax). Gần như không có blur.

**Hợp với 4 nghi thức.** Hợp Seven Hills (đồi giấy cắt) và Snow Path. Thanh cân bằng giống thước giấy. Hợp tinh thần "chậm".

**Rủi ro.**
- Nhiều cam và nâu thì ra mùa thu, không ra tuyết. Cần thêm trắng và lavender.
- Dễ trượt sang "cozy kawaii" như nhiều planner trên Pinterest.
- Hạt nhiễu phải là ảnh hoặc SVG tĩnh để nhẹ máy.
- Khó hoà với Mica (giấy là bề mặt đặc).

**Pin tham khảo.**
- "Grainy sunset": đồi cam lớp lớp, mặt trời đỏ, hạt nhiễu. https://www.pinterest.com/pin/340444053098655517/ (nguồn: Dribbble)
- "Abstract Snow Mountain": núi tuyết dạng sóng hồng đào, mặt trời đỏ, bề mặt có hạt. Ví dụ hiếm có cả tuyết và ấm. https://www.pinterest.com/pin/930697079312383523/ (nguồn: Displate)
- Đồi giấy cắt, sông xanh, hoàng hôn pastel. https://www.pinterest.com/pin/1152006779755862443/ (người đăng: M.Y Creative)
- "A day in the park": đồi vàng cam chồng lớp, mặt trời đỏ. https://www.pinterest.com/pin/658229301828244983/ (nguồn: Behance, Medha Prasad)
- "AMBER / INTERFACE": UI kit ấm, thành phần màu ivory, các ô màu cam nâu. https://www.pinterest.com/pin/1108378158348524846/ (người đăng: Buttons Have Neighbors)

---

### E. Soft Wellness UI: app "calm" chuẩn Dribbble

**Mô tả.** Nền xám ấm, thẻ trắng bo tròn, lời chào "Morning, …". Một thẻ chính có minh hoạ mặt trời nhỏ. Biểu đồ là các thanh pill dọc màu đất. Là dạng app wellness phổ biến nhất trên Pinterest.

**Palette gợi ý.**

| Vai trò | Hex |
|---|---|
| Nền | `#F3F0EC` |
| Thẻ | `#FFFFFF` |
| Cam brand | `#FF7A3D` |
| Alpenglow | `#F4A6B8` |
| Gold | `#F2C14E` |
| Chữ | `#2A2622` |

**Kiểu chữ.** Sans hiện đại (Inter, Plus Jakarta Sans). Tiêu đề đậm vừa.

**Minh hoạ, shape.** Minh hoạ nhỏ nằm trong thẻ. Pill, chip, avatar tròn.

**Chuyển động.** Chuyển cảnh UI thông thường, spring nhẹ.

**Hợp với 4 nghi thức.** Làm khung UI cho mọi màn được. Nhưng không tự kể chuyện "tuyết và mặt trời". Các nghi thức sẽ thành màn hình chức năng.

**Rủi ro.**
- Giống hàng trăm concept và giống Sunsama, Tiimo, Structured.
- Mẫu gốc hay có điểm thưởng, streak, mascot.
- Dễ dựng nhất trong các hướng.

**Pin tham khảo.**
- "Hi, Jose Maria": thẻ vàng cam có minh hoạ mặt trời, lịch tuần dạng chip. https://www.pinterest.com/pin/526499012706594338/ (người đăng: Saepul Rohman; nguồn: Instagram)
- "Morning, Budi": thẻ lời chào ấm, bên cạnh là bốn thanh pill dọc màu đất. Nhưng có mục "Points earned", phần nên bỏ. https://www.pinterest.com/pin/1081497298046326926/ (người đăng: Saepul Rohman; nguồn: Instagram)
- "DAYLIGHT": app wellness tông kem, tím, có cây và vòng phần trăm. https://www.pinterest.com/pin/1108378158351232501/ (nguồn: payhip, PixelKitui)
- "Daily planner app for a calmer day": nền kem, vòng tròn vàng lớn phía sau điện thoại. https://www.pinterest.com/pin/1128714725398384035/ (nguồn: loggd.life, công cụ 1-3-5)
- Pin có thông điệp "một màn hình, một quyết định": thẻ mặt trời và cột màu đất. https://www.pinterest.com/pin/1131036893954497912/ (nguồn: payhip, KitHabitat)

---

## 3. Ý tưởng theo từng màn

### Morning Rise

- **Vòng thở là quầng sáng cam mờ** trên nền trắng, không có viền. Phóng to khi hít, thu lại khi thở. https://www.pinterest.com/pin/733312751862407128/ (Breathus; nguồn: apppage.net)
- **Nền gradient san hô–đào** với quầng sáng ở giữa. Đổi màu chậm qua các nhịp thở. https://www.pinterest.com/pin/593982638386113859/ (người đăng: Madhav Khandal)
- **Nền tối ấm, một chấm sáng nhỏ**, chọn kiểu thở bằng hai thẻ, thanh trượt thời lượng. Gợi ý cho phiên bản tối của Morning Rise. https://www.pinterest.com/pin/640777853278520850/ (TIDE iOS; nguồn: Mobbin)
- **Ý nghĩ thành bông tuyết rơi**: tham khảo cách rải bông tuyết nhiều cỡ, nhiều độ mờ để có chiều sâu. https://www.pinterest.com/pin/455637687317070648/ (RealWeather UI, Michal Sambora; nguồn: Dribbble)
- **Giới hạn sức chứa**: planner "1-3-5" giới hạn số việc mỗi ngày. Cùng tinh thần với sức chứa 6 giờ. https://www.pinterest.com/pin/1128714725398384035/ (Loggd)

### Today / Sun Arc

- **Cung trắng mảnh trên thẻ kính, chấm sáng là mặt trời hiện tại.** Thêm khối việc thành đoạn dày hơn nằm trên cung. https://www.pinterest.com/pin/609182287136105429/
- **Dial cung mặt trời có giờ mọc và lặn ở hai đầu.** Áp vào 6:00 và 22:00. https://www.pinterest.com/pin/1098174690415330857/
- **Dial bán nguyệt cuộn được** (dự án WOVE): số lớn ở giữa, vạch chạy theo cung. Gợi ý tương tác kéo dọc cung. https://www.pinterest.com/pin/110760472073263804/ (nguồn: hellomonday.com)
- **Khối việc thành đoạn cung tô màu** quanh vòng tròn, nền xanh đêm. Lấy cách chia đoạn, bỏ tông tối. https://www.pinterest.com/pin/393009504979207383/ (3cycle; nguồn: app.itize.us)
- **Cung cam đồng tâm như mặt trời mọc**: dùng làm trang trí phía sau Sun Arc. https://www.pinterest.com/pin/1094445146959654404/
- **Thanh cân bằng work/life**: dùng hai pill dọc đặt cạnh nhau (Alpenglow và Gold), không dùng phần trăm. https://www.pinterest.com/pin/1081497298046326926/

### All Done / Snow Path

- **Dấu chân lượn từ dưới lên, kết thúc ở người và làng nhỏ.** Mỗi dấu chân là một việc đã xong. Tranh màu nước tím xanh nhạt. https://www.pinterest.com/pin/139752394667207828/ ("Snow Tracks"; người đăng: Neu Aubrey)
- **Dấu chân dẫn về căn nhà có cửa sổ sáng giữa đêm.** Ngôi nhà ấm là đời sống. https://www.pinterest.com/pin/775041417124705927/ (nguồn: Pngtree)
- **Dấu chân phát sáng cam trong tuyết lúc chạng vạng.** Việc vừa xong sáng lên rồi dịu dần. https://www.pinterest.com/pin/1141029255601250091/
- **"Let it snow": tuyết phủ dần lên cabin có cửa sổ ấm.** Dùng làm khoảnh khắc khép ngày. https://www.pinterest.com/pin/1134696068654675078/ (nguồn: lullpane.com)
- **Con đường uốn qua làng tuyết**, nhìn từ trên cao. Gợi ý bố cục toàn cảnh. https://www.pinterest.com/pin/114138171803372179/ (Marie-laure Cruschi; nguồn: Instagram)

### Weekly Settle / Seven Hills

- **Mỗi ngày là một ô vòm (khung hình viên thuốc) chứa ngọn đồi.** Bảy ô xếp hàng. https://www.pinterest.com/pin/748230925627126421/ (người đăng: namiko; tác giả ghi @1975cx trên Instagram)
- **Đồi tuyết tròn chồng lớp**: bảy đỉnh cao thấp theo độ đầy của ngày. https://www.pinterest.com/pin/1073967842402304326/
- **Đồi màu ấm chồng lớp với mặt trời** cho phiên bản Paper. https://www.pinterest.com/pin/658229301828244983/
- **Đường sườn núi mảnh như biểu đồ** ("The Alps", trực quan hoá dữ liệu núi). Gợi ý vẽ Seven Hills bằng nét, không tô đặc. https://www.pinterest.com/pin/796363146580656368/
- **Snow Day**: ngọn đồi phủ trắng hoàn toàn, có tuyết rơi, không số liệu. Tham khảo cảnh đồi lavender trắng. https://www.pinterest.com/pin/355573333088771617/

### Widget desktop

- **Widget Sun Arc dạng thẻ kính** nhỏ, nổi trên desktop. https://www.pinterest.com/pin/609182287136105429/
- **Widget lịch kính mờ** một khối: ngày to, thứ nhỏ, dải tuần. https://www.pinterest.com/pin/944348615612568135/ (người đăng: Moradi Hossein; nguồn: X @mhmoradii)
- **Bộ widget kính trên gradient**, nhiều cỡ ô. https://www.pinterest.com/pin/140315344637769511/
- **Glass trên Windows 11**: xem cách taskbar và menu kính hoà với hình nền. https://www.pinterest.com/pin/145170787983690619/ và https://www.pinterest.com/pin/4595219822428301696/

### Logo bông tuyết

- **Các mũi tên chữ V hội tụ vào tâm, xếp thành bông tuyết vuông.** Gần ý logo nhất. https://www.pinterest.com/pin/215821007135542166/ (người đăng: Fabianowski Krzysztof)
- **Dấu sao (asterisk) dựng trên lưới hình học**, có bản biến thể, nền be. Tham khảo cách trình bày lưới dựng logo. https://www.pinterest.com/pin/340725528067662318/ (người đăng: Antoine Peltier)
- **Bông tuyết cam có mũi tên đi lên** trên nền đen. Ý "mọc lên" (rise). https://www.pinterest.com/pin/1074812267315076901/ (nguồn: Dribbble, Samin)
- **Bông tuyết kem trên nền cam**: kiểm tra logo âm bản trên màu brand. https://www.pinterest.com/pin/707980003948976566/
- **"Altitude": poster cam, bông tuyết trắng, chữ chạy vòng tròn.** Gợi ý ảnh brand cho cửa hàng. https://www.pinterest.com/pin/968907307343951962/ (người đăng: Studio Inventiv)
- **Bông tuyết nửa đen nửa cam**: ý "tuyết và mặt trời" trong một ký hiệu. Là mẫu stock, chỉ lấy ý. https://www.pinterest.com/pin/696439529868454447/ (nguồn: Pngtree)

---

## 4. Pattern UI

### Nên học

- **Mỗi màn một vật thể chính**: một vòng thở, một cung, một con đường. Tham khảo Breathus và thẻ Dawn ở trên.
- **Lời chào kèm một thẻ minh hoạ lớn** ở đầu màn ("Morning, …"). Dùng cho Today. https://www.pinterest.com/pin/526499012706594338/
- **Thanh pill dọc bo tròn** thay cho biểu đồ cột cứng. Mềm, ít số. https://www.pinterest.com/pin/1081497298046326926/
- **Cảnh đổi theo giờ** (sáng, chiều, đêm) bằng cùng một tranh. https://www.pinterest.com/pin/716776096937794351/
- **Khung vòm hoặc viên thuốc** để đóng khung minh hoạ. https://www.pinterest.com/pin/748230925627126421/
- **Một điểm cam trên nền trung tính** để dẫn mắt. https://www.pinterest.com/pin/721561171573294329/

### Nên tránh

- **Dashboard dày đặc, kiểu "life OS"** gom habit, mood, tiền, XP vào một màn. https://www.pinterest.com/pin/1115485401475671047/ (người đăng tự mô tả là "Earn XP. Lvl Up IRL")
- **Điểm thưởng, streak, phần trăm hoàn thành.** Ví dụ mục "Points earned" trong mẫu "Morning, Budi". https://www.pinterest.com/pin/1081497298046326926/
- **Mascot và gamification** của app habit. https://www.pinterest.com/pin/599823244171784644/ (Loop habit tracker)
- **Cozy kawaii**: gấu, thỏ, icon cute phủ khắp UI. Đi lệch đối tượng người bận rộn. https://www.pinterest.com/pin/1058627456182858836/ (Daynest; nguồn: Behance)
- **Lưới time-block nhiều màu** như sổ planner giấy. Gây áp lực, trái với "ít lựa chọn". https://www.pinterest.com/pin/1119637157401484153/ (nguồn: Etsy)
- **Timeline dọc kèm icon màu** kiểu Structured và Tiimo. Dễ bị so sánh trực tiếp. https://www.pinterest.com/pin/1030268852273977318/ và https://www.pinterest.com/pin/1036672407993585341/

---

## 5. So sánh và đề xuất

Thang điểm 1–5, 5 là tốt nhất. "Khả thi" là độ dễ dựng bằng Tauri + React trên Windows.

| Hướng | Hợp tuyết và mặt trời | Cảm giác bình tĩnh | Khác biệt | Khả thi | Ghi chú |
|---|---|---|---|---|---|
| A. Sunrise Glass | 4 (mạnh về mặt trời) | 4 | 3 | 4 | Mica có sẵn trên Win 11; dễ giống app thời tiết |
| B. Snowscape Flat | 5 | 4 | 4 | 3 | Cần bộ minh hoạ riêng |
| C. Japanese Minimal | 4 | 5 | 4 | 4 | Có thể lạnh, cam ít nổi |
| D. Paper & Grain | 3 (thiên về ấm) | 4 | 4 | 3 | Dễ ra mùa thu; khó hợp Mica |
| E. Soft Wellness UI | 2 | 4 | 1 | 5 | Giống nhiều app cùng loại |

### Đề xuất thử tiếp

1. **B + A: "Tranh tuyết dưới kính bình minh".**
   - B lo phần thế giới: đồi, dấu chân, ngôi nhà, Seven Hills, Snow Day.
   - A lo phần UI nổi phía trên: thẻ kính, Sun Arc, widget, Mica.
   - Lý do: B kể được cả 4 nghi thức bằng một thế giới. A khớp với Windows và widget. Màu hồng Alpenglow và vàng Gold có sẵn trong cả hai.
   - Cần thử: một màn Today, có cảnh đồi tuyết làm nền và Sun Arc kính phía trên. Kiểm tra độ tương phản chữ.
2. **Lấy kỷ luật của C cho cả hệ thống.**
   - Mỗi màn chỉ một vật thể chính, nhiều khoảng trắng, cam chỉ cho điểm quan trọng (mặt trời, việc đang làm, nút chính).
   - Lý do: giữ được nguyên tắc ít chữ, ít lựa chọn. Chặn được xu hướng dồn dashboard của E.

D nên giữ làm phương án dự phòng nếu muốn ấm và "thủ công" hơn. E chỉ dùng làm chuẩn cho các thành phần UI cơ bản (thẻ, nút, form), không làm hướng hình ảnh.
