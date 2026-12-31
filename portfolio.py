# -*- coding: utf-8 -*-
"""Chạy: python portfolio.py  ->  tạo index.html + nhạc piano, rồi xem thử trên máy."""
import array, html, math, wave, webbrowser
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import quote

# ============ 1. BẠN TỰ ĐIỀN ============
THONG_TIN = {
    "Họ và tên": "Nguyễn Thị Thùy Dung",
    "Ngày sinh": "19/11/2008",
    "Mã sinh viên": "26100064",
    "Lớp": " VNU1001 QHY4",
    "Học phần": "VNU1001",
    "Trường": "Đại học Y Dược-Đại học Quốc gia Hà Nội",
    "Ngành học": "Y Khoa",
    "Email": "26100064@vnu.edu.vn",
}

# ============ 2. NỘI DUNG VIẾT SẴN (sửa cho đúng với bạn) ============
GIOI_THIEU = ("Xin chào! Mình là một sinh viên thích học hỏi và đang tập dùng công nghệ số, "
    "trí tuệ nhân tạo để học tập hiệu quả hơn. Trang này lưu lại hành trình của mình qua một học phần.")
SO_THICH = [
    ("🎹", "Nghe piano", "Những giai điệu nhẹ giúp mình tập trung khi ôn bài và thư giãn sau giờ học."),
    ("📚", "Đọc sách", "Mình thích sách về sức khỏe, tâm lý và phát triển bản thân."),
    ("🌿", "Đi dạo", "Một vòng đi bộ buổi chiều giúp đầu óc nhẹ hơn và ngủ ngon hơn."),
    ("💻", "Khám phá công nghệ", "Mình hay thử các công cụ mới để sắp xếp việc học gọn gàng hơn."),
]
BAI_TAP = [  # (tên, mục tiêu, việc đã làm, bài học rút ra)
    ("Thao tác với tệp tin và thư mục",
     "Thành thạo tạo, đổi tên, sao chép, di chuyển và xóa tệp, thư mục.",
     "Thực hành trên File Explorer: tạo thư mục, quản lý tệp văn bản, dùng phím tắt.",
     "Đặt tên rõ ràng và chia thư mục hợp lý giúp tìm tài liệu nhanh, tránh mất dữ liệu. Cần kiểm tra kỹ trước khi xóa."),
    ("Tìm kiếm và đánh giá thông tin học thuật",
     "Tìm và đánh giá thông tin từ nguồn đáng tin cậy.",
     "Tra cứu tài liệu, chấm độ tin cậy theo tác giả, nơi xuất bản, phương pháp, trích dẫn, tính cập nhật.",
     "Kết quả đứng đầu chưa chắc đáng tin nhất. Luôn kiểm tra nguồn gốc và trích dẫn đúng chuẩn Harvard."),
    ("Viết prompt hiệu quả",
     "Viết prompt tốt để khai thác mô hình ngôn ngữ trong học tập.",
     "So sánh prompt cơ bản, cải tiến và nâng cao cho ba tác vụ: tóm tắt, giải thích, tạo câu hỏi.",
     "Prompt càng rõ vai trò, bối cảnh, định dạng và ví dụ thì câu trả lời càng sát nhu cầu. Vẫn phải tự kiểm chứng."),
    ("Hợp tác trực tuyến trong dự án nhóm",
     "Dùng công cụ cộng tác và thể hiện khả năng tự quản lý.",
     "Theo dõi nhiệm vụ, cùng soạn tài liệu, lưu trữ tệp và trao đổi với nhóm trên nền tảng số.",
     "Phân việc rõ, có hạn hoàn thành và phản hồi sớm giúp nhóm ít chồng chéo và tin nhau hơn."),
    ("Sáng tạo nội dung với AI tạo sinh",
     "Dùng AI tạo sinh để hỗ trợ làm nội dung số.",
     "Kết hợp ít nhất ba công cụ AI, chỉnh sửa và ghép đầu ra với ý tưởng riêng.",
     "AI gợi ý nhanh nhưng dễ chung chung hoặc sai. Giá trị của sản phẩm đến từ việc mình chọn lọc và chịu trách nhiệm."),
    ("Sử dụng AI có trách nhiệm",
     "Dùng AI đúng đạo đức trong học tập và nghiên cứu.",
     "Tìm hiểu chính sách của trường, ghi lại prompt, xây dựng nguyên tắc cá nhân và infographic.",
     "AI là trợ lý, không làm thay. Cần minh bạch, trích dẫn việc dùng AI và không đưa dữ liệu nhạy cảm vào công cụ."),
]
TONG_KET = ("Qua các bài học, mình đi từ thao tác cơ bản đến việc tìm, đánh giá thông tin, cộng tác và dùng AI. "
    "Điều mình giữ lại là: sắp xếp khoa học, kiểm chứng trước khi tin và trung thực khi dùng công nghệ.")

# Phần giới thiệu thêm, mục tiêu, tổng kết
KY_NANG = ["Quản lý tệp tin", "Tìm kiếm học thuật", "Viết prompt", "Làm việc nhóm",
           "Sáng tạo nội dung số", "AI có trách nhiệm", "Trích dẫn Harvard", "Tư duy phản biện"]
CHAM_NGON = "Học cẩn thận hôm nay để chăm sóc tốt hơn ngày mai."
GIOI_THIEU_THEM = [
    "Trong thời đại công nghệ thay đổi nhanh, mình tin học tập không chỉ là tiếp nhận kiến thức mà còn là rèn tư duy độc lập, khả năng thích nghi và tinh thần chủ động.",
    "Portfolio này là nơi mình lưu lại sản phẩm, quá trình thực hiện và những điều rút ra khi học cách làm việc với công nghệ số và trí tuệ nhân tạo.",
]
# Mục tiêu: (thời điểm, tên, mô tả, [việc cụ thể], dấu hiệu đạt được)
MUC_TIEU = [
    ("Bước đầu", "Làm chủ công cụ số", "Biến chiếc máy tính thành góc học tập gọn gàng, tìm gì cũng thấy.",
     ["Đặt tên tệp theo môn và ngày", "Sao lưu tài liệu quan trọng", "Dùng phím tắt thường xuyên"], "Tìm lại một tài liệu chỉ trong chưa đầy một phút."),
    ("Tiếp theo", "Đọc và kiểm chứng như người làm nghiên cứu", "Trong y khoa, một thông tin sai có thể ảnh hưởng đến sức khỏe, nên nguồn tin phải rõ ràng.",
     ["Ưu tiên bài báo có bình duyệt", "Kiểm tra tác giả và năm xuất bản", "Trích dẫn đúng chuẩn"], "Giải thích được vì sao mình tin một nguồn."),
    ("Nâng cao", "Đồng hành cùng AI một cách tỉnh táo", "Dùng AI để hiểu sâu hơn, không để AI nghĩ thay.",
     ["Viết prompt có bối cảnh rõ ràng", "Đối chiếu câu trả lời với giáo trình", "Không nhập thông tin người bệnh"], "Tự trình bày lại được kiến thức bằng lời của mình."),
    ("Về lâu dài", "Trở thành đồng đội đáng tin cậy", "Người thầy thuốc hiếm khi làm việc một mình.",
     ["Nhận việc rõ ràng, đúng hạn", "Phản hồi và lắng nghe góp ý", "Chia sẻ tài liệu có tổ chức"], "Nhóm yên tâm khi giao việc cho mình."),
]
KY_NANG_CHINH = ["Quản lý dữ liệu khoa học", "Tìm và đánh giá thông tin", "Viết prompt hiệu quả", "Phối hợp nhóm trực tuyến", "Sáng tạo nội dung với AI"]
THAI_DO = ["Kiểm chứng trước khi tin", "Tôn trọng sở hữu trí tuệ", "Bảo mật thông tin", "Không phụ thuộc vào AI"]
KHO_KHAN = ["Làm quen công cụ mới", "Sắp xếp thời gian", "Đánh giá độ tin cậy của nguồn", "Diễn đạt ý thành prompt rõ ràng"]
VUOT_QUA = ["Kiên nhẫn", "Chủ động", "Biết hỏi đúng lúc"]
AP_DUNG = [
    ("Trong học tập", "Tìm và đối chiếu tài liệu cho các môn cơ sở; tự tạo câu hỏi ôn tập để nhớ lâu."),
    ("Cùng AI", "Nhờ AI giải thích cơ chế khó bằng ví dụ, rồi kiểm tra lại với giáo trình."),
    ("Nghiên cứu khoa học", "Quản lý tài liệu tham khảo, lưu phiên bản và trích dẫn minh bạch."),
    ("Nghề y sau này", "Giữ bí mật thông tin người bệnh và chịu trách nhiệm với mọi quyết định."),
]

# Chi tiết từng bài: (các bước thực hiện, kết quả). Theo đúng thứ tự bài 1 -> 6
CHI_TIET = [
    (["Mở File Explorer, tạo thư mục thực hành",
      "Tạo, đổi tên tệp; tạo thư mục con",
      "Sao chép, di chuyển, xóa và khôi phục tệp"],
     "Có cấu trúc thư mục gọn gàng và sử dụng được các phím tắt cơ bản."),
    (["Chọn chủ đề thuộc ngành học",
      "Thu thập ít nhất 10 tài liệu, trong đó ít nhất 5 bài báo khoa học",
      "Đánh giá độ tin cậy và xếp hạng"],
     "Báo cáo kèm bảng tổng hợp nguồn và tài liệu tham khảo chuẩn Harvard."),
    (["Chọn ba tác vụ học tập",
      "Viết ba mức prompt cho mỗi tác vụ",
      "Thử nghiệm, so sánh và phân tích"],
     "Bảng so sánh prompt và bộ mẹo viết prompt của riêng mình."),
    (["Chọn ít nhất ba công cụ cộng tác",
      "Nhận và theo dõi nhiệm vụ cá nhân",
      "Lưu ảnh minh chứng đóng góp"],
     "Nhật ký minh chứng thể hiện vai trò cá nhân trong nhóm."),
    (["Chọn dự án nội dung số",
      "Dùng ít nhất ba công cụ AI và ghi lại prompt",
      "Chỉnh sửa, so sánh và hoàn thiện"],
     "Sản phẩm hoàn chỉnh kèm phân tích vai trò và hạn chế của AI."),
    (["Tìm hiểu chính sách sử dụng AI của trường",
      "Thực hiện một nhiệm vụ học tập có AI hỗ trợ",
      "Phân tích đạo đức, lập nguyên tắc và infographic"],
     "Bộ 5-7 nguyên tắc cá nhân và infographic sử dụng AI có trách nhiệm."),
]

# ============ 3. TẠO NHẠC PIANO (bản gốc tự sáng tác, không lo bản quyền) ============
def tao_nhac(path, rate=22050, beat=0.55):
    hop_am = [(48,55,64),(43,55,62),(45,52,60),(41,53,57),(48,55,64),(41,53,57),(43,55,59),(48,55,64)]
    giai_dieu = [(76,79,76,72),(74,79,74,71),(72,76,72,69),(69,72,77,76),
                 (76,79,84,79),(77,76,72,69),(71,74,79,74),(72,0,0,0)]
    buf = [0.0] * int(rate * (len(hop_am) * 4 * beat + 4))
    def note(midi, start, vol, dur=3):
        f = 440 * 2 ** ((midi - 69) / 12); s = int(start * rate)
        for i in range(min(int(dur * rate), len(buf) - s)):
            t = i / rate; x = 2 * math.pi * f * t
            env = min(1, t / .015) * math.exp(-1.6 * t) * min(1, (dur - t) / .4)
            buf[s+i] += vol * env * (math.sin(x) + .25*math.sin(2*x)*math.exp(-3*t) + .08*math.sin(3*x)*math.exp(-5*t))
    for n, ((tram, a, b), gd) in enumerate(zip(hop_am, giai_dieu)):
        t0 = n * 4 * beat
        note(tram, t0, .25)
        for j, m in enumerate((a, b, a, b)): note(m, t0 + j * beat + beat/2, .09)
        for j, m in enumerate(gd):
            if m: note(m, t0 + j * beat, .32)
    peak = max(map(abs, buf))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(array.array("h", (int(x / peak * 18000) for x in buf)).tobytes())

# ============ 4. DỰNG TRANG WEB ============
goc = Path(__file__).parent
IMG = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
url = lambda p: quote(p.relative_to(goc).as_posix())
e = html.escape
def tim(folder, duoi):
    return sorted(p for p in folder.glob("*") if p.suffix.lower() in duoi)

for i in range(1, 7):
    (goc / "minhchung" / f"bai{i}").mkdir(parents=True, exist_ok=True)
(goc / "baitap").mkdir(exist_ok=True); (goc / "anh").mkdir(exist_ok=True)

nhac = goc / "nhac.mp3"          # có nhac.mp3 riêng thì dùng, không thì tự tạo
if not nhac.exists():
    nhac = goc / "piano_diu.wav"
    if not nhac.exists():
        print("Đang tạo nhạc piano..."); tao_nhac(nhac)

anh = tim(goc / "anh", IMG)
avatar = f'<img class="ava" src="{url(anh[0])}" alt="Ảnh cá nhân">' if anh else '<div class="ava">Ảnh của bạn</div>'
info = "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in THONG_TIN.items())
hobby = "".join(f"<li><span>{i}</span><h3>{t}</h3><p>{m}</p></li>" for i, t, m in SO_THICH)

bai = ""
for i, ((ten, muc, lam, hoc), (buoc, kq)) in enumerate(zip(BAI_TAP, CHI_TIET), 1):
    pdf = goc / "baitap" / f"bai{i}.pdf"
    link = url(pdf) if pdf.exists() else ""
    mc = "".join(f'<img loading="lazy" src="{url(p)}" alt="Minh chứng bài {i}">'
                 for p in tim(goc / "minhchung" / f"bai{i}", IMG))
    li = "".join(f"<li>{b}</li>" for b in buoc)
    anh_mc = f'<h4>📷 Minh chứng</h4><div class="mc">{mc}</div>' if mc else ""
    bai += f"""<article data-pdf="{link}" data-ten="Bài {i}: {e(ten)}">
<span class="nhan">Bài {i}</span><div class="so">0{i}</div><h3>{e(ten)}</h3>
<div class="nut"><button data-mo="gt">Giới thiệu</button><button class="chinh" data-mo="pdf">Xem bài tập</button></div>
<template class="t-gt"><div class="hop muc"><h4>🎯 Mục tiêu</h4><p>{muc}</p></div>
<div class="hop"><h4>🛠️ Quá trình thực hiện</h4><p>{lam}</p><ol class="buoc">{li}</ol></div>
<div class="hai"><div class="hop kq"><h4>🏆 Kết quả</h4><p>{kq}</p></div>
<div class="hop bh"><h4>💡 Bài học rút ra</h4><p>{hoc}</p></div></div>{anh_mc}</template></article>"""

ten_sv = e(THONG_TIN["Họ và tên"])
them = "".join(f"<p>{p}</p>" for p in GIOI_THIEU_THEM)
benh_an = "".join(f"<p><b>{e(k)}:</b> {e(v)}</p>" for k, v in THONG_TIN.items())
don = "".join(f"<li><b>{i} {t}</b><em>Liều dùng: {l}</em><br>{m}</li>"
              for (i, t, m), l in zip(SO_THICH, ["mỗi tối", "vài trang trước khi ngủ", "mỗi chiều", "khi tò mò"]))
lo_trinh = "".join(f'<div class="moc"><small>{a}</small><h3>{t}</h3><p>{m}</p><p>{" · ".join("✓ " + v for v in viec)}</p><i>Đích đến: {d}</i></div>'
                   for a, t, m, viec, d in MUC_TIEU)
buoc_di = "".join(f"<span><b>{i}</b>{b[0]}</span>" for i, b in enumerate(BAI_TAP, 1))
the_kn = "".join(f"<span>{k}</span>" for k in KY_NANG_CHINH) + "".join(f'<span class="net">{k}</span>' for k in THAI_DO)
cach = ["Mở ra dùng thử từng chức năng, ghi lại mẹo hay.", "Chia việc nhỏ và đặt hạn cho từng phần.",
        "Đối chiếu nhiều nguồn, xem tác giả và năm.", "Thêm vai trò, bối cảnh, ví dụ rồi thử lại."]
lat_the = "".join(f'<div class="lt" tabindex="0"><div class="lat"><div class="mat truoc">🤔<h4>{k}</h4></div><div class="mat sau">🌱<p>{c}</p></div></div></div>'
                  for k, c in zip(KHO_KHAN, cach))
cot = "".join(f'<div style="height:{90 + 45*i}px">{k}</div>' for i, k in enumerate(KHO_KHAN))
kq_vq = "".join(f"<span>{k}</span>" for k in VUOT_QUA)
ap_dung = "".join(f'<div><div class="so">0{i}</div><h3>{t}</h3><p>{m}</p></div>' for i, (t, m) in enumerate(AP_DUNG, 1))

TRANG = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Portfolio</title>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600&family=Fraunces:wght@600&display=swap" rel="stylesheet">
<style>
:root{--hoa:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ccircle cx='50' cy='50' r='34'/%3E%3Ccircle cx='50' cy='20' r='18'/%3E%3Ccircle cx='79' cy='41' r='18'/%3E%3Ccircle cx='68' cy='75' r='18'/%3E%3Ccircle cx='32' cy='75' r='18'/%3E%3Ccircle cx='21' cy='41' r='18'/%3E%3C/svg%3E");--nen:#f1f9f2;--mint:#cfead6;--la:#8fcaa0;--dam:#2f7a55;--chu:#23382c}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;background:var(--nen);color:var(--chu);font:16px/1.7 'Be Vietnam Pro',sans-serif}
h1,h2,h3{font-family:Fraunces,serif;color:var(--dam);line-height:1.3}h2{font-size:2rem}
nav{position:sticky;top:0;z-index:2;background:var(--mint);display:flex;flex-wrap:wrap;gap:8px 24px;justify-content:center;padding:14px}
nav a{color:var(--dam);text-decoration:none;font-weight:600}
section{max-width:1000px;margin:auto;padding:48px 20px}
.hero{display:flex;flex-wrap:wrap;gap:40px;align-items:center;justify-content:center}
.hero>div:last-child{flex:1 1 320px}h1{font-size:2.6rem;margin:0}
.tim{display:block;width:100%;height:50px;fill:none;stroke:var(--la);stroke-width:2.5}
dl{display:grid;grid-template-columns:auto 1fr;gap:6px 24px;background:#fff;padding:24px;border-radius:16px}dt{font-weight:600}dd{margin:0}
ul{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px}
li{background:var(--mint);padding:20px;border-radius:16px}li span{font-size:2rem}
.ds{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px;align-items:start}
article{background:#fff;padding:22px;border-radius:16px;border-top:6px solid var(--la)}
.hoc{background:var(--nen);padding:10px;border-radius:8px}
.btn{background:var(--dam);color:#fff;border:0;border-radius:30px;padding:10px 20px;font:inherit;cursor:pointer}
.mc img{width:100%;margin-top:10px;border-radius:8px;cursor:zoom-in}
dialog{width:min(900px,96vw);height:92vh;border:0;border-radius:16px;padding:0;background:var(--mint)}
.dau{position:sticky;top:0;background:var(--mint);display:flex;justify-content:space-between;gap:10px;padding:12px;align-items:center}
#nd>canvas,#nd img{display:block;width:96%;margin:0 auto 12px}
.khung{position:relative;transform:rotate(-3deg)}
.polaroid{width:330px;max-width:100%;padding:20px 20px 8px;text-align:center;border-radius:6px;box-shadow:0 14px 30px #245c3d40;
background:repeating-linear-gradient(90deg,#fff 0 9px,var(--mint) 9px 18px)}
.ava{width:100%;aspect-ratio:2/3;object-fit:cover;background:var(--mint);display:grid;place-items:center;border:4px solid #fff}
.polaroid i{display:block;margin-top:8px;background:#fff;border-radius:20px;font:600 1.1rem Fraunces,serif;color:var(--dam)}
.khung::after{content:"🌷";position:absolute;right:-14px;bottom:-12px;font-size:4rem}
h1 span{color:#3f9461}blockquote{margin:24px 0;padding:18px 24px;background:var(--mint);border-radius:16px;font:600 1.15rem Fraunces,serif}
.hop{background:#fff;border-radius:16px;padding:4px 20px 8px;margin-bottom:14px;border-left:6px solid var(--la)}
.muc{background:var(--mint);border-color:var(--dam)}.kq{background:#fff8e6;border-color:#e8c468}.bh{background:#fdeef2;border-color:#e7a1b4}
.hai{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}.hai .hop{margin:0}
.buoc{list-style:none;padding:0;counter-reset:b}.buoc li{counter-increment:b;display:flex;gap:12px;align-items:center;background:var(--nen);padding:8px 12px;margin:8px 0;border-radius:12px}
.buoc li::before{content:counter(b);background:var(--dam);color:#fff;border-radius:50%;min-width:28px;text-align:center}

.so{font:600 5.5rem/1.1 Fraunces,serif;color:transparent;-webkit-text-stroke:2px var(--dam)}
.nhan{background:var(--mint);border-radius:20px;padding:4px 14px;font-weight:600}
article{display:flex;flex-direction:column;align-items:flex-start}article h3{flex:1}
.nut{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%}
.nut button,.dau button,.dau a{border:1.5px solid var(--dam);background:#fff;color:var(--dam);border-radius:30px;padding:8px 14px;font:600 15px inherit;cursor:pointer;text-decoration:none}
.nut .chinh{background:var(--dam);color:#fff}
h4{margin:16px 0 4px;color:var(--dam)}#nd{padding:16px}
dialog.pdf{width:100vw;max-width:100vw;height:100vh;max-height:100vh;border-radius:0}
#trang{overflow-x:auto}#trang canvas{display:block;margin:0 auto 14px;box-shadow:0 2px 10px #0003}
.dau{flex-wrap:wrap;z-index:1}
#nhacBtn{position:fixed;right:16px;top:70px;z-index:3}#fx{position:fixed;left:16px;bottom:16px;z-index:3}
nav{top:10px;width:fit-content;max-width:94%;margin:10px auto;border-radius:40px;box-shadow:0 6px 20px #245c3d22}
#tien{position:fixed;top:0;left:0;height:5px;background:var(--dam);z-index:5;width:0}
#the{text-align:center;min-height:85vh}.to{font-size:clamp(3rem,13vw,9rem)}
.the{display:inline-block;background:linear-gradient(145deg,#fff,var(--mint));padding:24px 44px;border-radius:24px;box-shadow:0 20px 40px #245c3d33;transition:transform .2s}
.chay{overflow:hidden;background:var(--dam);color:#fff;white-space:nowrap;padding:12px 0}.chay div{display:inline-block;animation:chay 25s linear infinite}.chay span{margin:0 20px}
@keyframes chay{to{transform:translateX(-50%)}}
.the,.khung{animation:noi 5s ease-in-out infinite}@keyframes noi{50%{translate:0 -12px}}
article,li{transition:transform .25s,box-shadow .25s}article:hover,li:hover{transform:translateY(-6px);box-shadow:0 14px 28px #245c3d2e}
section:not(#the){opacity:0;transform:translateY(30px);transition:.7s}section.hien{opacity:1!important;transform:none!important}
#hoa i{position:fixed;top:-30px;z-index:1;pointer-events:none;font-style:normal;animation:roi linear infinite}@keyframes roi{to{transform:translateY(110vh) rotate(360deg)}}
.tat *,.tat *::before{animation:none!important;transition:none!important}.tat section{opacity:1!important;transform:none!important}.tat #hoa{display:none}
.doi{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:30px}
.benhan{background:repeating-linear-gradient(#fff 0 31px,var(--mint) 31px 32px);padding:10px 24px;border-left:4px double #d98fa3;transform:rotate(-1deg)}.benhan p{margin:0;line-height:32px}
.don{border:2px dashed var(--dam);border-radius:4px 60px 4px 4px;padding:8px 24px}.don li{margin:12px 0}.don em{display:block;font-size:13px}
.lotrinh{border-left:3px dotted var(--la);margin-left:10px}.moc{position:relative;padding:0 0 26px 30px}.moc::before{content:"🌱";position:absolute;left:-15px;top:0;font-size:1.4rem}
.moc:nth-child(even){margin-left:8%}.moc small{color:#3f9461;font-weight:600}.moc h3{margin:0}.moc i{border-bottom:3px solid var(--la)}
.buocdi{display:flex;flex-wrap:wrap;gap:14px}.buocdi span{flex:1 1 120px;text-align:center;font-size:14px}.buocdi b{display:block;width:42px;line-height:40px;margin:0 auto 6px;border:2px solid #a8e6b8;border-radius:50%}
.nhan-kn{display:flex;flex-wrap:wrap;gap:10px;align-items:center}.nhan-kn span{background:var(--dam);color:#fff;border-radius:30px;padding:8px 18px}.nhan-kn .net{background:none;color:var(--chu);border:1.5px dashed var(--dam)}
.cot{display:flex;flex-wrap:wrap;align-items:flex-end;gap:12px;margin:16px 0}.cot div{flex:1 1 130px;display:flex;align-items:flex-end;padding:14px;border-radius:18px 18px 4px 4px;background:var(--dam);color:#fff}.cot div:nth-child(even){background:var(--la);color:var(--chu)}
.apdung{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:20px}.apdung>div{border-top:2px solid #8fcaa0;border-left:2px solid #8fcaa0;border-radius:22px 0 0 0;padding:0 14px}.apdung .so{-webkit-text-stroke-color:#a8e6b8;font-size:3rem}
.day{width:14px;height:60px;margin:auto;background:linear-gradient(var(--la),var(--dam));border-radius:8px}
.the{width:290px;height:440px;padding:0;background:none;box-shadow:none;perspective:900px;cursor:pointer;transform-origin:top center;animation:dua 4s ease-in-out infinite}
@keyframes dua{0%,100%{rotate:-3deg}50%{rotate:3deg}}
.lat{position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .7s}.up>.lat{transform:rotateY(180deg)}
.mat{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:22px;padding:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.the .mat{background:linear-gradient(120deg,#fff,#d9f3e1,#fde9ef,#fff);background-size:300% 300%;animation:anh 7s linear infinite;border:3px solid #fff;box-shadow:0 20px 40px #2f7a5540}
@keyframes anh{50%{background-position:100% 100%}}.sau{transform:rotateY(180deg)}
.the .ava{width:130px;height:170px;border-radius:70px 70px 14px 14px}.the h3{margin:10px 0 0}.the p{margin:4px}
.vach{width:170px;height:30px;margin-top:10px;background:repeating-linear-gradient(90deg,var(--chu) 0 2px,transparent 2px 5px,var(--chu) 5px 6px,transparent 6px 10px)}
.nhip{display:flex;flex-wrap:wrap;gap:10px;background:repeating-linear-gradient(90deg,transparent 0 23px,#8fcaa033 23px 24px),#fff;padding:20px;border-radius:20px}
.nhip span{flex:1 1 120px;text-align:center;font-size:14px}.nhip span:nth-child(even){translate:0 14px}.nhip b{display:block;font-size:22px;color:#d9718f}.nhip b::before{content:"♥ "}
.nhan-kn span{background:linear-gradient(90deg,#bfe6ca 50%,#fde3ea 50%);color:var(--chu)}
.bo{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px;margin-bottom:16px}.lt{height:190px;perspective:800px;cursor:pointer}
.lt .truoc{background:#fff;border:2px solid var(--mint)}.lt .sau{background:var(--mint)}.lt:hover>.lat{transform:rotateY(180deg)}
.ghim{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:22px}.ghim>div{position:relative;background:#fff8d9;padding:22px 16px 6px;box-shadow:3px 6px 14px #0000001a;rotate:-2deg;transition:rotate .3s}
.ghim>div:nth-child(even){background:#fde9ef;rotate:2deg}.ghim>div:hover{rotate:0deg}.ghim>div::before{content:"📌";position:absolute;top:-12px;left:46%;font-size:1.4rem}.ghim .so{display:none}
.thu{max-width:860px;margin:30px auto 50px;text-align:center;background:#fff;padding:24px;border:6px dashed var(--mint);border-radius:28px}
.dap path{stroke:#d9718f;stroke-dasharray:600;animation:ve 3s linear infinite}@keyframes ve{from{stroke-dashoffset:600}to{stroke-dashoffset:-600}}
footer{background:var(--mint);padding:16px 20px 30px}footer>div{max-width:1000px;margin:auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:24px}
footer a{color:var(--dam)}footer>div a{display:block;text-decoration:none}footer h3,footer h4{margin:0 0 8px}.cuoi{text-align:center;border-top:1px solid var(--la);max-width:1000px;margin:24px auto 0;padding-top:12px;font-size:14px}
.tia{position:fixed;pointer-events:none;z-index:9;animation:tan .8s forwards}@keyframes tan{to{opacity:0;translate:0 24px;scale:.4}}
nav a{padding:4px 14px;border-radius:20px;transition:.25s}
nav a:hover,nav a:focus-visible{background:var(--dam);color:#fff;transform:translateY(-2px)}
.ds{grid-auto-rows:1fr;align-items:stretch}
</style></head><body>
<div id="tien"></div><div id="hoa"></div><button class="btn" id="fx">⏸ Tắt hiệu ứng</button>
<nav><a href="#the">Thẻ</a><a href="#chu">Giới thiệu</a><a href="#mt">Mục tiêu</a><a href="#bt">Dự án</a><a href="#tk">Tổng kết</a></nav>
<section id="the"><h1 class="to">PORTFOLIO</h1><p>Hành trình kỹ năng số và trí tuệ nhân tạo</p>
<div class="day"></div><div class="the" tabindex="0"><div class="lat">
<div class="mat truoc"><b>THẺ PORTFOLIO</b>@AVATAR@<h3>@TEN@</h3><p>@NGANH@</p><div class="vach"></div></div>
<div class="mat sau"><h3>Xin chào 👋</h3><p>6 dự án học tập</p><p>Công nghệ số và ứng dụng trí tuệ nhân tạo</p><p>“@CHAMNGON@”</p></div></div></div>
<p><small>Chạm vào thẻ để lật</small></p><a href="#chu"><button class="btn">Khám phá</button></a>
</section>
<section class="hero" id="chu"><div class="khung"><div class="polaroid">@AVATAR@<i>@TEN@ ★</i></div></div>
<div><h1>Xin chào, mình là <span>@TEN@</span></h1><p><b>@NGANH@</b></p>
<p>@GIOITHIEU@</p><svg class="tim" viewBox="0 0 400 50" preserveAspectRatio="none"><path d="M0 25H130l12-10 12 10h14l10-22 14 44 10-22h30q14-20 28 0H400"/></svg>
</div></section>
<section id="gt"><h2>Về mình</h2>@THEM@<blockquote>“@CHAMNGON@”</blockquote>
<div class="doi"><div class="benhan"><h3>🩺 Hồ sơ của mình</h3>@BENHAN@<p><b>Triệu chứng:</b> tò mò, thích học điều mới.</p><p><b>Chẩn đoán:</b> đang trên đường trở thành một người thầy thuốc tử tế.</p></div>
<div class="don"><h3>℞ Đơn thuốc cho tinh thần</h3><ol>@DON@</ol></div></div></section>
<section id="mt"><h2>Lộ trình mục tiêu</h2><p>Bốn chặng đường, đi từ việc nhỏ hằng ngày đến phẩm chất mình muốn mang theo vào nghề.</p><div class="lotrinh">@LOTRINH@</div></section>
<section id="bt"><h2>Dự án học tập</h2><p>Sáu bài tập, mỗi bài có phần giới thiệu và bài làm PDF xem ngay tại trang.</p><div class="ds">@BAI@</div></section>
<section id="tk"><h2>Sổ tay hành trình</h2><p>@TONGKET@</p>
<h3>💓 Sáu nhịp trải nghiệm</h3><div class="nhip">@BUOCDI@</div>
<h3>💊 Tủ thuốc kỹ năng</h3><div class="nhan-kn">@KYNANG@</div>
<h3>🃏 Khó khăn và cách mình gỡ</h3><p>Chạm vào từng lá để xem.</p><div class="bo">@LATTHE@</div><div class="nhan-kn"><b>Mình rèn được:</b>@VUOTQUA@</div>
<h3>📌 Ghim cho tương lai</h3><div class="ghim">@APDUNG@</div></section>
<div class="thu"><h2>Hẹn gặp ở chặng sau 💌</h2><p>Một học phần khép lại, còn thói quen học hỏi thì ở lại cùng mình.</p>
<svg class="tim dap" viewBox="0 0 400 50" preserveAspectRatio="none"><path d="M0 25H130l12-10 12 10h14l10-22 14 44 10-22h30q14-20 28 0H400"/></svg></div>
<footer><div><div><h3>@TEN@</h3><p>@NGANH@<br>Portfolio học tập cá nhân</p></div>
<div><h4>Khám phá</h4><a href="#chu">Giới thiệu</a><a href="#mt">Mục tiêu</a><a href="#bt">Dự án</a><a href="#tk">Tổng kết</a></div>
<div><h4>Liên hệ</h4><p>@EMAIL@<br>Môn Nhập môn công nghệ số và ứng dụng trí tuệ nhân tạo</p></div></div>
<p class="cuoi">© 2026 @TEN@ · <a href="#the">Về đầu trang ↑</a></p></footer>
<dialog id="xem"><div class="dau"><b id="td"></b><span id="cc">
<span id="so"></span> <span id="st"></span> <button id="nho">−</button> <button id="to">+</button> <a id="tai" download>⬇ Tải PDF</a></span>
<button onclick="xem.close()">✕ Đóng</button></div><div id="nd"></div></dialog>
<audio id="am" src="@NHAC@" loop preload="auto"></audio><button class="btn" id="nhacBtn">🎵 Bật nhạc</button>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
<script>
const $=id=>document.getElementById(id), am=$('am'), nb=$('nhacBtn'); am.volume=.35;
am.onplay=()=>nb.textContent='⏸ Tắt nhạc'; am.onpause=()=>nb.textContent='🎵 Bật nhạc';
// hiệu ứng
const goc=document.documentElement, fx=$('fx');
function datFx(tat){goc.classList.toggle('tat',tat);fx.textContent=tat?'▶ Bật hiệu ứng':'⏸ Tắt hiệu ứng'}
let tat=matchMedia('(prefers-reduced-motion: reduce)').matches;
try{const l=localStorage.getItem('tat');if(l!==null)tat=l==='1'}catch(e){}
datFx(tat);
fx.onclick=()=>{tat=!tat;datFx(tat);try{localStorage.setItem('tat',tat?'1':'0')}catch(e){}};
for(let i=0;i<14;i++){const h=document.createElement('i');h.textContent=i%3?'🌸':'🍃';
  h.style.cssText=`left:${Math.random()*100}vw;animation-duration:${9+Math.random()*9}s;animation-delay:${-Math.random()*15}s;opacity:.7`;$('hoa').appendChild(h)}
const thay=new IntersectionObserver(ds=>ds.forEach(d=>{if(d.isIntersecting)d.target.classList.add('hien')}),{threshold:.05});
document.querySelectorAll('section').forEach(x=>thay.observe(x));
addEventListener('scroll',()=>$('tien').style.width=scrollY/(goc.scrollHeight-innerHeight)*100+'%');
// lật thẻ
document.querySelectorAll('.the,.lt').forEach(x=>{x.onclick=()=>x.classList.toggle('up');x.onkeydown=e=>{if(e.key==='Enter')x.click()}});
// lấp lánh theo chuột
let cu=0;addEventListener('pointermove',ev=>{if(tat||Date.now()-cu<70)return;cu=Date.now();
  const t=document.createElement('span');t.className='tia';t.textContent=Math.random()<.5?'✨':'🌸';t.style.left=ev.clientX+8+'px';t.style.top=ev.clientY+8+'px';
  document.body.appendChild(t);setTimeout(()=>t.remove(),800)});
// gõ chữ tiêu đề
const td1=document.querySelector('.to'), chu=td1.textContent;
if(!tat){let i=0;td1.textContent=' ';const g=setInterval(()=>{td1.textContent=chu.slice(0,++i);if(i>=chu.length)clearInterval(g)},160)}
// số trang đang xem
$('xem').addEventListener('scroll',()=>{const c=[...document.querySelectorAll('#trang canvas')];if(!c.length||!doc)return;
  let k=0;c.forEach((x,i)=>{if(x.getBoundingClientRect().top<innerHeight/2)k=i});$('so').textContent='Trang '+(k+1)+'/'+doc.numPages});
nb.onclick=()=>am.paused?am.play():am.pause();
// Trình duyệt chặn tự phát, nên nhạc bắt đầu ở lần bấm đầu tiên
document.addEventListener('click',ev=>{if(ev.target!==nb)am.play().catch(()=>{})},{once:true});
let lan=0, doc=null, zoom=1;
function mo(ten,laPdf){lan++;$('td').textContent=ten;$('nd').innerHTML='';$('cc').hidden=!laPdf;
  $('xem').className=laPdf?'pdf':'';if(!$('xem').open)$('xem').showModal();$('xem').scrollTop=0}
async function ve(){
  const n=++lan, rong=Math.min(900,$('nd').clientWidth-32);
  const hop=document.createElement('div');hop.id='trang';$('nd').innerHTML='';$('nd').appendChild(hop);
  $('so').textContent='Trang 1/'+doc.numPages;$('st').textContent=Math.round(zoom*100)+'%';
  for(let i=1;i<=doc.numPages;i++){
    const p=await doc.getPage(i); if(n!==lan)return;
    const s=rong*zoom/p.getViewport({scale:1}).width, v=p.getViewport({scale:s*2}), c=document.createElement('canvas');
    c.width=v.width;c.height=v.height;c.style.width=v.width/2+'px';hop.appendChild(c);
    await p.render({canvasContext:c.getContext('2d'),viewport:v}).promise;
  }
}
async function taiPdf(link){
  pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
  return pdfjsLib.getDocument(link).promise;
}
document.querySelectorAll('[data-mo]').forEach(b=>b.onclick=async()=>{
  const a=b.closest('article'), loai=b.dataset.mo, link=a.dataset.pdf, ten=a.dataset.ten;
  mo(ten,loai==='pdf'&&link); const n=lan;
  if(loai!=='pdf') $('nd').appendChild(a.querySelector('.t-'+loai).content.cloneNode(true));
  if(loai==='gt') return;
  if(!link){ if(loai==='pdf')$('nd').textContent='Bài làm chưa được tải lên.'; return }
  try{
    const d=await taiPdf(link); if(n!==lan)return;
    if(loai==='pdf'){doc=d;zoom=1;$('tai').href=link;ve()}
    else{ // xem nhanh: trang đầu tiên
      const p=await d.getPage(1), v=p.getViewport({scale:1.5}), c=document.createElement('canvas');
      c.width=v.width;c.height=v.height;c.style.width='100%';
      await p.render({canvasContext:c.getContext('2d'),viewport:v}).promise; if(n===lan)$('nd').prepend(c);
    }
  }catch(err){$('nd').textContent='Không mở được PDF. Hãy kiểm tra file và mạng.'}
});
$('to').onclick=()=>{zoom=Math.min(2.5,zoom+.25);ve()};
$('nho').onclick=()=>{zoom=Math.max(.5,zoom-.25);ve()};
</script></body></html>"""

for k, v in {"@AVATAR@": avatar, "@TEN@": ten_sv, "@BENHAN@": benh_an, "@DON@": don, "@LOTRINH@": lo_trinh, "@BUOCDI@": buoc_di,
             "@KYNANG@": the_kn, "@COT@": cot, "@LATTHE@": lat_the, "@VUOTQUA@": kq_vq, "@APDUNG@": ap_dung, "@NGANH@": e("Ngành " + THONG_TIN["Ngành học"]),
             "@EMAIL@": e(THONG_TIN["Email"]), "@THEM@": them, "@CHAMNGON@": CHAM_NGON,
             "@GIOITHIEU@": GIOI_THIEU, "@INFO@": info, "@HOBBY@": hobby,
             "@BAI@": bai, "@TONGKET@": TONG_KET, "@NHAC@": url(nhac)}.items():
    TRANG = TRANG.replace(k, v)
(goc / "index.html").write_text(TRANG, encoding="utf-8")
print("Đã tạo index.html")

if __name__ == "__main__":
    may_chu = ThreadingHTTPServer(("127.0.0.1", 8000), partial(SimpleHTTPRequestHandler, directory=str(goc)))
    print("Xem thử tại http://127.0.0.1:8000  (Ctrl+C để dừng)")
    webbrowser.open("http://127.0.0.1:8000")
    may_chu.serve_forever()
