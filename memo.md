# Teardown sản phẩm AI: Duolingo

- **Sản phẩm:** Duolingo, ứng dụng học ngoại ngữ (Duolingo, Inc., NASDAQ: DUOL)
- **Họ tên:** Nguyễn Văn Ba
- **Mã học viên:** 2A202603489
- **Vì sao chọn:** Duolingo nằm trong nhóm "Học tập" của đề và cho phép kiểm chứng trực tiếp câu hỏi *"thói quen, nội dung, chuyên môn dạy học có giữ được người học khi model mạnh lên?"*. Duolingo là một trong những công ty tiêu dùng đầu tiên đưa GPT-4 vào sản phẩm (03/2023). Đến 2025, chính các hãng model đã bước vào mảng học ngôn ngữ: Google ra Little Language Lessons (04/2025) và chế độ luyện tập trong Google Translate (08/2025), OpenAI dùng "app học tiếng Pháp" làm demo khi ra mắt GPT-5 (08/2025). Cổ phiếu Duolingo giảm sau các sự kiện này ([Yahoo Finance](https://finance.yahoo.com/news/duolingo-stock-soars-after-earnings-forfeits-roughly-half-its-gains-after-openai-gpt-5-demo-190748745.html), [Fortune](https://fortune.com/2025/08/27/duolingo-existential-crisis-ai-google-translate-language-learning-live-translation/)). Duolingo lại công bố số người dùng mỗi ngày (DAU) hằng quý, nên có thể kiểm luận điểm bằng số liệu công khai.

> Quy ước: mọi khẳng định đều có link. Chỗ nào là suy luận của tôi thì ghi **(giả định)**. Chỗ nào chỉ có nguồn thứ cấp hoặc các nguồn lệch nhau thì ghi **(nguồn thứ cấp)**. Số liệu tài chính và người dùng ưu tiên lấy từ thư gửi cổ đông nộp lên SEC.

---

## §1 Timeline: các nước đi lớn

| Thời điểm | Nước đi | Bối cảnh lúc đó | Vì sao là nước đi lớn | Link |
|---|---|---|---|---|
| 14/03/2023 | Ra gói **Duolingo Max** ($29,99/tháng) chạy **GPT-4**, với 2 tính năng: *Explain My Answer* (giải thích vì sao đúng hay sai) và *Roleplay* (hội thoại nhập vai) | Cùng ngày OpenAI ra GPT-4. ChatGPT mới ra được 3,5 tháng. Duolingo đã niêm yết, đang tăng trưởng | Lần đầu Duolingo **bán AI như một gói cao cấp riêng**. Đây là phép thử xem người học có trả thêm tiền cho phần AI không | [blog.duolingo.com/duolingo-max](https://blog.duolingo.com/duolingo-max), [TechCrunch](https://techcrunch.com/2023/03/14/duolingo-launches-new-subscription-tier-with-access-to-ai-tutor-powered-by-gpt-4), [OpenAI customer story](https://openai.com/index/duolingo) |
| 24/09/2024 | Tại Duocon 2024 ra **Video Call với Lily** (gọi điện luyện nói với nhân vật AI theo thời gian thực) và **Adventures** (khám phá tình huống đời thường dạng game) | OpenAI vừa ra GPT-4o (05/2024) với khả năng hội thoại giọng nói thời gian thực ([OpenAI](https://openai.com/index/hello-gpt-4o/)). Ô chat nào cũng bắt đầu "nói" được | Đưa AI vào đúng chỗ bài tập dạng thẻ của Duolingo yếu nhất: **luyện nói tự do** | [blog.duolingo.com/video-call](https://blog.duolingo.com/video-call), [heise](https://heise.de/en/news/Duolingo-expands-offering-with-AI-video-calls-with-Lillie-and-more-9951940.html) |
| 28–30/04/2025 | CEO gửi email nội bộ **"Duolingo is going to be AI-first"**: cắt dần cộng tác viên ở những việc AI làm được. 2 ngày sau ra **148 khoá học mới làm bằng AI** (gấp đôi số khoá, chủ yếu trình độ A1–A2) | CEO nói 100 khoá đầu mất khoảng 12 năm, 148 khoá mới chưa tới 1 năm. Cùng tuần đó Google ra **Little Language Lessons** chạy Gemini ([Google](https://blog.google/outreach-initiatives/education/little-language-lessons/)) | Đổi **cách sản xuất nội dung** từ người viết sang AI sinh, người duyệt. Đồng thời gây làn sóng phản đối, CEO phải lên tiếng giải thích | [Duolingo IR](https://investors.duolingo.com/news-releases/news-release-details/duolingo-launches-148-new-language-courses), [TechCrunch](https://techcrunch.com/2025/04/30/duolingo-launches-148-courses-created-with-ai-after-sharing-plans-to-replace-contractors-with-ai), [Fortune](https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/) |
| 05/11/2025 | Báo cáo Q3/2025: **đổi ưu tiên sang "tăng người dùng hơn tăng doanh thu"** và "dạy tốt hơn" (teaching better) trong các thử nghiệm A/B | DAU vượt 50 triệu (+36% so với cùng kỳ). 3 tháng trước đó, hãng model liên tục bước vào: ChatGPT Study Mode (07/2025, [OpenAI](https://openai.com/index/chatgpt-study-mode/)), demo app học tiếng Pháp của GPT-5 (08/2025, [Yahoo Finance](https://finance.yahoo.com/news/duolingo-stock-soars-after-earnings-forfeits-roughly-half-its-gains-after-openai-gpt-5-demo-190748745.html)), Google Translate Practice (08/2025, [TechCrunch](https://www.techcrunch.com/2025/08/26/google-translate-takes-on-duolingo-with-new-language-learning-tools/)) | Nước đi chiến lược: **chấp nhận hy sinh doanh thu ngắn hạn để giữ lượng người học mỗi ngày**. Cổ phiếu giảm khoảng 19–30% tuỳ nguồn và thời điểm đo | [Duolingo IR Q3/2025](https://duolingo.gcs-web.com/news-releases/news-release-details/duolingo-surpasses-50-million-daily-active-users-grows-dau-36), [Finviz](https://finviz.com/news/220357/duol-q3-deep-dive-user-growth-prioritized-over-monetization-amid-strategic-ai-investments) |
| 03/11/2026 | Báo cáo Q3/2026: **"sunset Duolingo Max"**, tức ngừng bán gói Max mới và chuyển người dùng Max cá nhân sang gói Super Family cùng giá. **Video Call không giới hạn cho mọi thuê bao Super** trước cuối năm | DAU 64,9 triệu (+29%). Tăng trưởng thuê bao trả phí chậm dần (13,1 triệu, +14%). Google Translate Practice đã có theo dõi tiến độ hằng ngày | **Gỡ bỏ chính nước đi 03/2023**: AI không còn là gói cao cấp mà thành tính năng nền. Tôi đọc đây là dấu hiệu phần AI không giữ được giá bán riêng **(suy luận)** | [Thư cổ đông Q3/2026 (SEC)](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026069474/q3fy26duolingo9-30x26share.htm) |

---

## §2 JTBD và bốn lực

**Nhóm người dùng chính:** người đi làm hoặc sinh viên **tự học một ngoại ngữ ở trình độ mới bắt đầu đến sơ cấp (A1–A2)**, không có lịch học cố định, và **đã từng bắt đầu rồi bỏ dở** ít nhất một lần.

**JTBD chính:**
> "Khi tôi đã quyết tâm học một ngoại ngữ cho chuyến đi, công việc hay sở thích, nhưng lịch kín và những lần tự học trước đều bỏ dở sau vài tuần, tôi muốn giữ được nhịp học mỗi ngày bằng những khoảng rảnh ngắn, để tích luỹ dần tới mức giao tiếp cơ bản mà không lại bỏ cuộc giữa chừng."

**JTBD phụ (luyện nói):**
> "Khi tôi sắp phải nói chuyện bằng ngoại ngữ nhưng ngại nói sai trước người thật, tôi muốn được tập nói trước ở nơi không ai đánh giá mình, để tự tin hơn khi nói chuyện thật."

**Trước đây người dùng làm việc này bằng cách nào:** đăng ký lớp ở trung tâm ngoại ngữ (cố định giờ, tốn tiền), tự học bằng sách hoặc flashcard (Anki), xem YouTube, thuê gia sư hay tìm bạn trao đổi ngôn ngữ để luyện nói. Từ 2023 có thêm cách mở ChatGPT, bật chế độ giọng nói và tự yêu cầu "hãy làm giáo viên tiếng Pháp của tôi".

### Bốn lực

| Lực | Cụ thể với Duolingo | Bằng chứng |
|---|---|---|
| **Đẩy** (cách cũ phiền ở đâu) | (1) Trung tâm đắt và cố định giờ, người đi làm khó theo. (2) Tự học bằng sách không có ai nhắc, nên **bỏ sau vài tuần**. (3) Luyện nói với người thật thì ngại sai và khó tìm người phù hợp | (1), (2) là **(giả định)** từ mô tả JTBD. (3) chính là vấn đề Video Call nhắm tới ([blog Video Call](https://blog.duolingo.com/video-call)) |
| **Kéo** (Duolingo hút ở điểm nào) | (1) **Miễn phí**, bài học 3–5 phút. (2) **Trò chơi hoá**: chuỗi ngày (streak), điểm XP, giải đấu, nhân vật, nên việc học có cảm giác như chơi game. (3) Luyện nói với AI qua Video Call, hiện đã mở cho mọi thuê bao Super. (4) Rất nhiều ngôn ngữ sau đợt 148 khoá mới | Review VN 1 sao: *"Mình rất thích học Duolingo vì dễ học và có cảm giác như đang cày một tựa game thật sự điều đó làm mình chăm học hơn"* ([evidence/](evidence/)). [148 khoá](https://investors.duolingo.com/news-releases/news-release-details/duolingo-launches-148-new-language-courses). [Thư cổ đông Q3/2026](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026069474/q3fy26duolingo9-30x26share.htm) |
| **Thói quen** (giữ ở cách cũ) | (1) Đã đóng tiền khoá học ở trung tâm, tin giáo viên thật hơn app. (2) Người đã quen tự hỏi ChatGPT thì thấy không cần thêm một app riêng. (3) Định kiến "app chỉ là trò chơi, không học được thật" | (1), (2) là **(giả định)**. (3): review US 1 sao: *"It should probably be categorized as entertainment instead of education"*, review VN 1 sao: *"Nó chỉ dễ thương chứ không bổ ích"* ([evidence/](evidence/)) |
| **Nỗi lo** (lo khi đổi sang Duolingo) | (1) **"Học app có nói được thật không?"** (2) Nội dung do AI sinh có lỗi, chấm bài cứng nhắc. (3) **Bị ép trả tiền**: hệ thống năng lượng (energy) chặn giữa bài, quảng cáo, gói dùng thử tự gia hạn và trừ tiền. (4) Cảm giác app "chạy theo AI, bỏ người" sau email AI-first | Review App Store (bảng bên dưới). [Android Authority: "why I quit"](https://www.androidauthority.com/duolingo-broken-updated-courses-why-i-quit-3686405/). [The 74](https://www.the74million.org/article/as-duolingo-turns-to-ai-some-users-say-language-app-has-joined-the-dark-side/) |

### Bằng chứng từ review thật của người dùng (thay cho dùng thử)

Đề cho phép dùng review của người dùng thật. Tôi lấy **500 review mới nhất trên App Store** qua nguồn RSS công khai của Apple: [US](https://itunes.apple.com/us/rss/customerreviews/page=1/id=570060128/sortby=mostrecent/json), 250 review ngày 28/11/2026, và [VN](https://itunes.apple.com/vn/rss/customerreviews/page=1/id=570060128/sortby=mostrecent/json), 250 review từ 22 đến 28/11/2026. Dữ liệu thô và script phân loại nằm trong thư mục [evidence/](evidence/).

| | US | VN |
|---|---|---|
| Số review | 250 | 250 |
| 5 sao | 157 (63%) | 147 (59%) |
| 1–2 sao | 39 (16%) | 58 (23%) |

Phân loại theo từ khoá trong 97 review 1–2 sao (một review có thể thuộc nhiều nhóm, đây là phân loại thô):

| Nhóm phàn nàn | Số review |
|---|---|
| Tiền: paywall, ép mua Super, **tự gia hạn và trừ tiền** | 28 |
| Chất lượng nội dung, chấm bài cứng nhắc, "chỉ dạy cơ bản" | 15 |
| Hệ thống năng lượng (energy) | 13 |
| Quảng cáo | 10 |
| Liên quan AI (Video Call, nhận giọng, "AI slop") | 6 |
| Streak | 5 |

Một số review tiêu biểu (trích nguyên văn):
- *"I have been using Duolingo since 2020. After a few minutes a day for 2278 days, I learned quite a bit of Spanish… But in 2025 they pivoted to financial engineering instead of education - starting with going "AI first" and firing all the humans. Since then, the quality has been slowly declining…"* (US, 1 sao).
- Một review tiếng Nga trên store US kể **mất chuỗi 304 ngày vì hết năng lượng** giữa bài (1 sao).
- *"1 câu có nhiều cách nói khác nhau nhưng nó không chấp nhận, nó bắt phải y hệt văn bản"* (VN, 1 sao).
- *"Mình có dùng thử, có huỷ gia hạn. Nhưng vẫn bị trừ qua Apple, tự động trừ 860k cho gói 1 năm luôn"* (VN, 1 sao).

**Điều rút ra:** người dùng không hài lòng **gần như không nhắc tới ChatGPT hay Google Translate như lựa chọn thay thế**, chỉ 6/97 review liên quan tới AI. Họ phàn nàn về cách Duolingo kiếm tiền.

**Lực mạnh nhất: lực kéo (miễn phí cộng trò chơi hoá).** Lực này thắng cả thói quen cũ lẫn nỗi lo: khoảng 6/10 review gần nhất cho 5 sao, và DAU vẫn tăng đều qua mọi quý, từ 50,5 triệu (Q3/2025) lên 64,9 triệu (Q3/2026) ([SEC](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026069474/q3fy26duolingo9-30x26share.htm)). Lực kéo đến từ **game hoá chứ không từ AI**. Bằng chứng: gói Max chạy AI đã bị ngừng bán (§1), và review gần như không nhắc tới AI. Khi người học đã ở lại đủ lâu, streak còn biến thành lực giữ họ trước sức hút của ô chat AI. Đợt "Streak Revival" 06/2026 có **15,4 triệu người tham gia** khôi phục chuỗi ([Thư cổ đông Q2/2026, SEC](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026053299/q2fy26duolingo6-30x26share.htm)). Lực cần theo dõi là nỗi lo (3): nó đánh thẳng vào chữ "miễn phí" của lực kéo.

---

## §3 Wrapper hay moat

### Bậc 1 + 2: Bóc lớp, bằng chứng và thử "model ngày mai"

Câu hỏi thử: *"Nếu model nền ngày mai tự dạy được ngoại ngữ (giải thích ngữ pháp, hội thoại, tự sinh bài tập, chấm bài), lớp này còn giúp người học tốt hơn ở điểm nào?"*

| # | Lớp | Có? | Bằng chứng | Nhãn: model ngày mai | Vì sao |
|---|---|---|---|---|---|
| 1 | **Model nền** | Có, **đi thuê**: GPT-4 cho Max, model open-weight cho Video Call **(nguồn thứ cấp)** | [OpenAI customer story](https://openai.com/index/duolingo). [ibl.ai](https://ibl.ai/blog/duolingo-video-call-ai-cost-open-weight-models): chi phí giảm từ khoảng 30 cent xuống dưới 1 cent mỗi cuộc gọi | **Bù model yếu (loại 1)** | Ai cũng thuê được cùng model. Model Birdbrain do Duolingo tự làm được tính ở lớp 6 vì giá trị của nó nằm ở dữ liệu |
| 2 | **Giao diện và prompt cho AI** (Explain My Answer, Roleplay, Video Call) | Có | [Duolingo Max](https://blog.duolingo.com/duolingo-max), [Video Call](https://blog.duolingo.com/video-call) | **Bù model yếu (loại 1)** | Ô chat giọng nói nào cũng giải thích và hội thoại được. Google Translate Practice đã có luyện nghe và nói theo trình độ ([Google Help](https://support.google.com/translate/answer/16475590)). Phần nhân vật (Lily) thì thuộc lớp 4 (game hoá), không phải phần AI |
| 3 | **Nội dung bài học và chấm bài** (148 khoá A1–A2 do AI sinh, bài tập so đáp án) | Có | [148 khoá](https://investors.duolingo.com/news-releases/news-release-details/duolingo-launches-148-new-language-courses). Review 1 sao: *"bắt phải y hệt văn bản"* ([evidence/](evidence/)) | **Bù model yếu (loại 1)** | Duolingo làm 148 khoá trong 1 năm bằng AI thì đối thủ có model cũng làm được. Google Little Language Lessons sinh bài học theo tình huống bất kỳ ([Google](https://blog.google/outreach-initiatives/education/little-language-lessons/)). Chấm bài so đáp án cứng là điểm yếu mà model mạnh hơn sửa được, vì nó chấm theo nghĩa |
| 4 | **Quy trình học hằng ngày: thói quen và game hoá** (streak, nhắc nhở, giải đấu, nhân vật, bài học 5 phút) | Có, đây là lõi sản phẩm | Streak Revival: 15,4 triệu người ([Q2/2026](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026053299/q2fy26duolingo6-30x26share.htm)). Review: người học 2.278 ngày liên tục, người mất chuỗi 304 ngày ([evidence/](evidence/)) | **Bền (loại 2), nhưng đang bị chính Duolingo làm sứt** | Model giỏi hơn không làm người ta **tự mở app mỗi ngày**. Vấn đề của người tự học là bỏ cuộc, không phải thiếu lời giải thích. Rủi ro: trong 97 review 1–2 sao, nhóm lớn nhất là về tiền, năng lượng và quảng cáo, có người mất chuỗi 304 ngày vì hết năng lượng |
| 5 | **Tích hợp vào công cụ hằng ngày** (lịch, email, công cụ làm việc) | **Yếu** | Duolingo là app riêng, chỉ có thông báo đẩy và email nhắc. Review 1 sao phàn nàn *"Too many adds and emails even with notifications off"* ([evidence/](evidence/)) | **Không phải lớp giá trị** | Duolingo không nằm trong công cụ làm việc của người dùng. Chỗ đứng hằng ngày đến từ thói quen (lớp 4), không từ tích hợp. Ngược lại, Google Translate đã có sẵn trên điện thoại của hàng trăm triệu người **(giả định về quy mô)**, nên đây là lợi thế của hãng model |
| 6 | **Dữ liệu riêng của người học** (lịch sử học: từ đã biết, lỗi hay sai, lúc dễ quên, chuỗi ngày) và dữ liệu tổng hợp cho model Birdbrain | Có | Birdbrain chọn độ khó bài tập dựa trên điểm mạnh và yếu của từng người ([IEEE Spectrum](https://spectrum.ieee.org/duolingo)). DAU 64,9 triệu ([SEC](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026069474/q3fy26duolingo9-30x26share.htm)) | **Bền (loại 2)** | Lịch sử học của từng người nằm trong Duolingo và không mang sang ô chat được. Tôi không thấy tính năng xuất tiến độ học **(giả định)**. Thuật toán ôn tập ngắt quãng (spaced repetition) thì là kiến thức mở (Anki dùng được), nên giá trị nằm ở **dữ liệu**, không nằm ở thuật toán. Model ngày mai không biết người học này hay quên từ nào |
| 7 | **Cách đánh giá chất lượng** (A/B test, chuẩn CEFR, Duolingo Score cùng thang 160 với DET) | Có | Duolingo Score dùng thang 160 giống Duolingo English Test, khoá học tới B2 ([blog Duolingo Score](https://blog.duolingo.com/duolingo-score/)). Từ Q3/2025, A/B test ưu tiên "dạy tốt hơn" ([Finviz](https://finviz.com/news/220357/duol-q3-deep-dive-user-growth-prioritized-over-monetization-amid-strategic-ai-investments)) | **Bền (loại 2), nhưng đang bị nghi ngờ** | Định nghĩa "tốt" bằng thang đo gắn với một bài thi được trường đại học công nhận thì ô chat không có. Điểm yếu: đội duyệt nội dung đã thu hẹp sau email AI-first (§1), và review phàn nàn lỗi nội dung (15/97) |
| 8 | **Kênh và lòng tin** (thương hiệu, Duolingo English Test) | Có | DET được hơn 6.000 chương trình và trường chấp nhận ([blog DET](https://blog.englishtest.duolingo.com/duolingo-english-test-accepting-universities)). Lòng tin bị trừ điểm vì email AI-first ([Fortune](https://fortune.com/2025/08/18/duolingo-ceo-admits-controversial-ai-memo-did-not-give-enough-context-insists-company-never-laid-off-full-time-employees/)) và phàn nàn tự gia hạn, trừ tiền ở VN ([evidence/](evidence/)) | **Bền (loại 2)** | Trường đại học công nhận chứng chỉ là **lòng tin thể chế**, mất nhiều năm mới có, không phải năng lực của model |
| 9 | **Phụ thuộc model** | Đổi model: **dễ**. Chi phí suy luận: **tăng** | Video Call miễn phí cho mọi Super làm số cuộc gọi AI tăng. Duolingo nói đang tiếp tục giảm chi phí AI trên mỗi đơn vị (*"continue driving our per-unit AI costs down"*, [Q3/2026](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026069474/q3fy26duolingo9-30x26share.htm)) | **Rủi ro chi phí, không phải lớp giá trị** | Duolingo dùng nhiều nguồn model nên không sợ bị cắt nguồn. Rủi ro thật là **bị thay thế** (người học dùng thẳng ô chat) và **biên lợi nhuận** khi AI thành tính năng miễn phí |

**Nối với §2:**
- Lớp giúp làm **JTBD chính** ("giữ nhịp học mỗi ngày") tốt nhất là lớp 4 (thói quen) và lớp 6 (chọn bài vừa sức nên không nản).
- Lớp giúp **JTBD phụ** (luyện nói) là lớp 2, tức lớp yếu nhất trước model ngày mai.
- Lớp tạo **lực giữ mạnh nhất** là lớp 4 kết hợp lớp 6. Chuỗi ngày và lịch sử học tích luỹ là chi phí chuyển đổi riêng của từng người.

### Bậc 3: Thử "chép trong 6 tháng" (chỉ với các lớp bền)

| Lớp bền | Muốn chép cần gì | Chép được trong 6 tháng? | Hãng model đã bước vào chưa? (nước đi thật) | Ghép với lớp nào |
|---|---|---|---|---|
| **4. Thói quen và game hoá** | Chép cơ chế (sao hằng ngày, streak, nhắc nhở) thì vài tuần. Khó chép là **chuỗi ngày đã tích luỹ** của từng người, hệ nhân vật và nhiều năm A/B test để biết nhắc thế nào thì người ta quay lại mà không thấy phiền | **Một phần**: cơ chế chép được, chuỗi tích luỹ thì không | **Có, và đang chép thẳng vào lớp này.** Google Translate Practice theo dõi tiến độ hằng ngày, có "daily activities star" ([Google Help](https://support.google.com/translate/answer/16475590)). Widget streak đang được phát triển ([Android Authority](https://www.androidauthority.com/google-translate-practice-widget-android-3682119/)). OpenAI nói Study Mode có thể thêm đặt mục tiêu và theo dõi tiến độ ([OpenAI](https://openai.com/index/chatgpt-study-mode/)) | Thói quen sinh dữ liệu (6). Dữ liệu chọn bài vừa sức nên người học không bỏ cuộc (4) |
| **6. Dữ liệu học của từng người** | Cần **hàng chục triệu người học mỗi ngày trong nhiều năm**. Không mua được, phải có lớp 4 trước | **Không** | Google có lượng người dùng Translate lớn nhưng Practice còn giới hạn ở một số cặp ngôn ngữ và quốc gia ([Google Help](https://support.google.com/translate/answer/16475590)) | Ghép với 4 và 7 |
| **7. Đánh giá chất lượng (CEFR, thang 160)** | Đội đo lường và đánh giá (psychometrics), một thang đo được bên ngoài công nhận: **1–2 năm (giả định)** | **Không** | Chưa thấy hãng model nào công bố thang trình độ hay nghiên cứu hiệu quả học tập cho tính năng luyện ngôn ngữ **(giả định, chưa tìm thấy nguồn phản bác)** | Ghép với 6 (dữ liệu để chạy A/B) và 8 (thang 160 dùng chung với DET) |
| **8. Lòng tin thể chế (DET)** | Hàng nghìn trường đại học phải duyệt và đối chiếu với IELTS hay TOEFL. Mất **nhiều năm** | **Không** | Chưa có hãng model nào ra bài thi chứng chỉ ngôn ngữ **(giả định)** | Ghép với 7. **Chưa ghép chặt với app**: DET là sản phẩm riêng, Duolingo Score trong app chưa phải chứng chỉ |

**Cách các lớp ghép khớp và chỗ chưa khớp:**
Streak và game hoá (4) → hàng chục triệu lượt học mỗi ngày → dữ liệu học (6) → Birdbrain chọn bài vừa sức, A/B test đo cái gì giữ chân hay dạy tốt (7) → người học ít bỏ cuộc, giữ chuỗi (4). Hãng model đã chép được **lớp 2 và 3** gần như ngay lập tức và đang chép **cơ chế** của lớp 4. Muốn thay hẳn Duolingo, họ phải chép cả vòng 4–6–7. Có hai chỗ **chưa ghép chặt**:
- Lớp 4 đang bị chính cách kiếm tiền bào mòn (năng lượng, quảng cáo, tự gia hạn).
- Lớp 8 (DET) vẫn tách khỏi app: điểm trong app chưa thành chứng chỉ được công nhận.

Bằng chứng định lượng: sau cú sốc 08/2025, DAU **không giảm** nhưng tốc độ tăng **chậm lại** từ +36% (Q3/2025) xuống +23% (Q2/2026), rồi tăng lại +29% (Q3/2026) ([Q2/2026](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026053299/q2fy26duolingo6-30x26share.htm), [Q3/2026](https://www.sec.gov/Archives/edgar/data/0001562088/000162828026069474/q3fy26duolingo9-30x26share.htm)). Vòng này chịu được áp lực nhưng không miễn nhiễm.

### Bậc 4: Kết luận

| Độ dày | Có khớp với Duolingo không? |
|---|---|
| Mỏng | Không. Đúng nếu chỉ xét riêng phần AI (lớp 1, 2, 3 đều là loại 1), nhưng phần AI không phải thứ người dùng thuê |
| **Vừa** | **Chọn mức này.** Có lớp bền thật (thói quen, dữ liệu học, thang đo và lòng tin DET), nhưng cơ chế của lớp thói quen đang bị Google chép, và các lớp **chưa ghép chặt**: lớp thói quen bị cách kiếm tiền bào mòn, DET tách khỏi app |
| Dày | Chưa. Cần DET hoặc thang 160 nối thẳng vào việc học hằng ngày, và lớp thói quen không bị chính Duolingo làm sứt |

> **Lớp bọc của Duolingo vừa**, vì toàn bộ phần AI (giải thích, hội thoại, sinh bài, chấm bài) là bù model yếu, còn các lớp bền (thói quen hằng ngày, dữ liệu học của từng người, thang đo và lòng tin của DET) là thật nhưng chưa ghép chặt: lớp thói quen đang bị chính cách kiếm tiền bào mòn và cơ chế của nó đang bị Google Translate chép. **Kết luận này sai nếu** DAU của Duolingo giảm so với cùng kỳ trong hai quý liên tiếp trong 12 tháng tới (khi đó lớp bọc mỏng hơn tôi đánh giá), hoặc nếu Duolingo nối được điểm trong app thành chứng chỉ được trường công nhận mà DAU vẫn tăng (khi đó lớp bọc đã thành dày).

---

## §4 Dự đoán (12/2026 → 12/2027)

**Dự đoán 1: Nới hệ thống năng lượng cho người dùng miễn phí.**
- **Dự đoán:** trong 6–12 tháng tới Duolingo sẽ **nới hệ thống năng lượng (energy)** cho bản miễn phí, ví dụ không trừ năng lượng khi trả lời đúng, tăng năng lượng miễn phí mỗi ngày, hoặc không để hết năng lượng làm mất streak. Duolingo **sẽ không** quay lại bán một gói "AI cao cấp" riêng.
- **Dựa trên lớp:** lớp 4 (thói quen, bền) đang bị chính cách kiếm tiền làm sứt, nên Duolingo phải sửa lớp này thay vì kiếm tiền từ lớp 2 (AI, loại 1).
- **Lập luận:**
  - Nước đi 11/2025 (§1) đặt tăng người dùng lên trên tăng doanh thu.
  - Ở buổi họp công bố kết quả Q3/2026, ban lãnh đạo nói đội kiếm tiền không được làm trải nghiệm miễn phí tệ đi thêm nữa ([Investing.com](https://www.investing.com/news/transcripts/earnings-call-transcript-duolingo-q3-2026-revenue-beats-as-users-accelerate-93CH-4996909)).
  - Lực mạnh nhất ở §2 là lực kéo "miễn phí cộng game", trong khi 13/97 review 1–2 sao gần nhất nhắm thẳng vào năng lượng.
- **Kiểm được bằng:** thư cổ đông Q1–Q3/2027 và trang hỗ trợ của Duolingo về năng lượng.

**Dự đoán 2: Biến điểm trong app thành chứng chỉ.**
- **Dự đoán:** trong 12 tháng tới Duolingo sẽ ra một **chứng nhận trình độ có kiểm chứng** dựa trên Duolingo Score cho ít nhất một ngôn ngữ ngoài tiếng Anh (ví dụ Tây Ban Nha hoặc Pháp), dùng cùng thang 160 và hạ tầng thi của DET.
- **Dựa trên lớp:** lớp 7 (thang đo) và lớp 8 (lòng tin DET). Đây là hai lớp bền mà hãng model chưa bước vào. Nước đi này lấp đúng chỗ "chưa ghép chặt" ở Bậc 4.
- **Lập luận:**
  - Duolingo Score đã dùng thang 160 giống DET và khoá học đã tới B2 ([blog Duolingo Score](https://blog.duolingo.com/duolingo-score/)).
  - Nước đi 11/2025 (§1) chuyển trọng tâm sang "dạy tốt hơn".
  - Nỗi lo (1) và định kiến "app chỉ là trò chơi" ở §2 chỉ được giải quyết bằng một chứng nhận mà bên ngoài công nhận **(giả định về cách Duolingo sẽ làm)**.
- **Kiểm được bằng:** trang [englishtest.duolingo.com](https://englishtest.duolingo.com) và trang IR của Duolingo trong năm 2027.

---

## §5 AI log

### 5.1 Tổng quan

| Hạng mục | Nội dung |
|---|---|
| Công cụ | Claude Code (Claude Opus 5.5, Anthropic) trong VS Code, có tìm kiếm web và chạy script |
| Phạm vi AI tham gia | Tìm và tổng hợp nguồn, thu thập và phân loại review, viết nháp các phần §1–§4, kiểm link, đối chiếu số liệu với văn bản gốc |
| Vai trò của tôi | Định hướng đề tài, quyết định chọn và đổi sản phẩm, đặt nguyên tắc nguồn, yêu cầu soát chéo và chỉnh sửa, duyệt bản cuối |
| Nguyên tắc nguồn | (1) Mọi khẳng định có link, nếu không thì ghi "(giả định)". (2) Thứ tự ưu tiên nguồn: SEC và trang IR của Duolingo, rồi blog chính thức, rồi báo lớn, rồi nguồn khác. (3) Nguồn lệch nhau thì ghi khoảng giá trị, không chọn một số. (4) Trích review đúng nguyên văn |

### 5.2 Phân công theo từng phần

| Phần | AI | Tôi | Kiểm chứng |
|---|---|---|---|
| Bước 0: chọn sản phẩm | Viết bản đầu với Cursor. Sau đó đề xuất Duolingo | Bác bản Cursor vì chưa sát nhóm gợi ý của đề và khó tự trải nghiệm. Chọn Duolingo | Đối chiếu với 3 điều kiện của Bước 0 |
| §1 Timeline | Tìm nguồn, đề xuất 5 nước đi | Duyệt danh sách | Mỗi mốc có ít nhất 2 nguồn. Mốc Q3/2025 và Q3/2026 được đối chiếu với thư cổ đông trên SEC |
| §2 JTBD và bốn lực | Viết nháp, thu thập 500 review App Store (US và VN) và phân loại bằng script | Duyệt, yêu cầu sửa sau soát chéo | Dữ liệu và script lưu trong [evidence/](evidence/). Mọi câu trích được dò lại với file CSV gốc |
| §3 Wrapper hay moat | Viết nháp bảng lớp, nhãn, bảng Bậc 3 và kết luận | Duyệt, yêu cầu sửa sau soát chéo | Mỗi nhãn "bền" có bằng chứng số liệu. Có 3 lớp là loại 1 và 2 lớp "không phải lớp giá trị" |
| §4 Dự đoán | Viết nháp | Duyệt | Mỗi dự đoán trỏ về 1 lớp ở §3, 1 nước đi hoặc 1 lực, và có tiêu chí kiểm chứng |
| Soát chéo | Một agent AI độc lập chấm memo theo thang điểm của đề | Yêu cầu sửa toàn bộ lỗi được nêu | Xem mục 5.3 |

### 5.3 Kiểm chứng đã thực hiện
- **Soát chéo theo thang chấm:** bản nháp được ước khoảng 64/90 điểm (không tính §5). Các lỗi đã sửa:
  - Kết luận "vừa tới dày" không đúng ba mức của đề, nên chốt là "vừa".
  - Bản nháp nói DAU "tăng tốc", trong khi tốc độ tăng thực tế giảm từ 36% xuống 23% rồi lên lại 29%.
  - Lực thói quen áp dụng sai hướng.
  - JTBD viết theo tính năng.
  - §1 nhắc vụ Chegg sai thời điểm.
  - Một số khẳng định thiếu link.
  - Thiếu các nước đi thật của hãng model (Google Little Language Lessons, ChatGPT Study Mode, theo dõi tiến độ hằng ngày trong Google Translate Practice).
  - Dự đoán 2 trùng với tính năng đã có (Duolingo Score).
- **Đối chiếu văn bản gốc trên SEC (thư cổ đông Q2/2026 và Q3/2026):**
  - DAU 50,5 triệu → 64,9 triệu (+29%); tốc độ tăng Q2/2026 là +23%.
  - Thuê bao trả phí 11,5 triệu → 13,1 triệu (+14%).
  - *"we've decided to sunset Duolingo Max"*.
  - Video Call *"available to all Super subscribers by the end of this year"*.
  - *"15.4 million learners revived their streaks"*.
- **Kiểm link:** 26/30 link mở được bằng script. 4 link chặn truy cập tự động (2 trang Duolingo IR, Finviz, Investing.com) được tôi mở bằng trình duyệt.
- **Kiểm trích dẫn review:** sửa 4 câu từng bị diễn đạt lại về đúng nguyên văn. Loại 1 review bị hiểu sai ngữ cảnh (chuỗi "570 days" là chuỗi *không học*).

### 5.4 Thông tin đã loại sau khi kiểm

| Thông tin | Lý do loại |
|---|---|
| "Hơn 5 triệu người có streak trên 1 năm" | Không truy được về tài liệu của Duolingo. Thay bằng số liệu Streak Revival có trên SEC |
| "Duolingo Max chạy GPT-4o" | Chỉ có nguồn bên thứ ba. Giữ thông tin GPT-4 có nguồn chính thức |
| "Cổ phiếu giảm 38% vì demo GPT-5" | Là mức giảm tích luỹ 3 tháng tính từ đỉnh, không phải trong ngày, nên dễ phóng đại |
| "DET được 6.500+ trường chấp nhận", "cả 8 trường Ivy League" | Blog chính thức ghi 6.000+. Thông tin Ivy League không kiểm chắc được |
| Mức giảm cổ phiếu sau Q3/2025 | Các nguồn ghi 19%, 21% hoặc 30%. Ghi khoảng "19–30%" |
| Video Call cho "mọi thuê bao trả phí" | Thư cổ đông ghi "all Super subscribers". Dùng đúng chữ gốc |

### 5.5 Giới hạn
- Bằng chứng trải nghiệm người dùng dựa trên 500 review App Store trong 1 tuần (22–28/11/2026) thay vì phiên dùng thử có ghi chép. Phân loại theo từ khoá là phân loại thô.
- Câu "không làm trải nghiệm miễn phí tệ đi" lấy từ bản ghi buổi họp công bố kết quả (Investing.com), không có trong thư cổ đông.
- Thông tin Video Call chuyển sang model open-weight chỉ có một nguồn thứ cấp (ibl.ai).
- Các ô "(giả định)" là suy luận, chưa có nguồn xác nhận.
- Soát chéo do agent AI thực hiện, không phải bạn cùng bàn, nên có thể còn điểm mù chung với AI viết bài.
