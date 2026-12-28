#!/usr/bin/env python3
"""Build the EN / VI one-page CV as HTML, then print to PDF with Chromium."""
import sys, html
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent

CONTENT = {
    "en": {
        "lang": "en",
        "name": "Dang Nguyen Trung Nguyen",
        "role": "Control and automation engineer, robotics and computer vision",
        "lbl_email": "Email", "lbl_phone": "Phone", "lbl_loc": "Location",
        "email": "dangnguyentrungnguyen49@gmail.com",
        "phone": "+84 974 534 726",
        "loc": "Dong Nai, Vietnam",
        "h_summary": "Profile",
        "summary": "Control and automation engineer (graduated Very Good, GPA 8.17/10). Strongest in control programming and communication between devices, with YOLO-based perception on an autonomous vehicle and competition robots. Passionate about robotics, image processing and AI.",
        "h_edu": "Education",
        "edu": [{
            "title": "Engineer's Degree, Automation and Control Engineering Technology",
            "org": "Lac Hong University, Dong Nai, Vietnam (AUN-QA accredited program)",
            "date": "Jul 2026",
            "bullets": ["Graduated Very Good. GPA 8.17/10."],
        }],
        "h_proj": "Projects",
        "proj": [
            {
                "title": "Robocon 2026, team LH-FOF (Fist of Fury)",
                "org": "Vietnam champion. 2nd runner-up at ABU Robocon 2026, Hong Kong.",
                "date": "2026, year 4",
                "bullets": [
                    "Wrote the basic motion code, inter-device communication and signal passing, and designated-position movement for robot R1.",
                    "Designed and programmed the robot's touchscreen interface, connected over USART.",
                    "At ABU Robocon, improved the communication protocol and handled team logistics.",
                ],
            },
            {
                "title": "Autonomous 1/10-scale car, Bosch Future Mobility Challenge 2025",
                "org": "Team of five with one mentor. Semi-finalist, top 72 teams worldwide.",
                "date": "2025, year 3",
                "bullets": [
                    "Programmed the vehicle's control. Steering comes from lane detection (HSV, region of interest, Canny edges, Hough transform) smoothed with an exponential moving average.",
                    "Set up YOLOv5 to detect traffic signs, pedestrians, vehicles and intersections. Trained on about 1,500 self-collected, labeled images; about 90% detection accuracy on a real track.",
                    "Stack: ROS, Gazebo simulation, Jetson Nano, Raspberry Pi 5, serial link to the motor and servo board.",
                ],
            },
                     {
                "title": "EPICS 6, community engineering project",
                "org": "Reached the final round. LHU Team 2 was one of the six best products.",
                "date": "2024, year 2",
                "bullets": [
                    "Coder and presenter for Farmer-Support, a modular drone that sprays grapefruit trees, with a new positioning method and tree and disease classification models.",
                ],
            },
            {
                "title": "EPICS 5, community engineering project",
                "org": "Reached the final round.",
                "date": "2023, year 1",
                "bullets": [
                    "Supporting member of team Seven Stars, which built a smart water bottle base (reminders, water level, heating) at about one third of the price of comparable smart bottles. Presented it to judges in English.",
                ],
            },
        ],
        "h_pub": "Publication",
        "pub": {
            "authors": "Cao The Vinh, Nguyen Thanh De, <b>Dang Nguyen Trung Nguyen</b>, Truong Duy Thanh Nhan, Tien-Loc Le.",
            "title": "Image processing technology and deep learning models for developing self-driving cars.",
            "venue": "<i>Lac Hong University Journal of Science</i>, 2025, 15(1), 91–94. ISSN 2525-2186.",
        },
        "h_exp": "Experience",
        "exp": [{
            "title": "Intern, Jidoka (placed at CTC, a textile manufacturer)",
            "org": "",
            "date": "2 months",
            "bullets": [
                "Interpreted between Vietnamese and English for a foreign expert during hydraulic machine installation.",
                "Completed the wiring from the machines to the electrical cabinets.",
            ],
        }],
        "side": [
            ("Skills", [
                ("Programming", "Python, C"),
                ("Robotics", "ROS, Gazebo, YOLOv5"),
                ("Embedded", "Microcontrollers, USART and serial links, Jetson Nano, Raspberry Pi"),
                ("Industrial", "PLC, control cabinet wiring"),
                ("CAD", "SolidWorks"),
            ]),
            ("Languages", [
                ("English", "Upper-intermediate (B2)"),
            ]),
            ("Certificates", [
                ("CSWA", "SOLIDWORKS Design Associate, May 2026"),
                ("IELTS Academic", "6.0 overall (L 6.0, R 6.0, W 5.5, S 5.5), Oct 2026"),
                ("EnglishWorks", "STEM-focused English course and scholarship, 2024"),
                ("EPICS", "ASU and Dow Vietnam certificate of achievement, 2023 to 24"),
            ]),
            ("Awards", [
                ("2026", "Vietnam Robocon champion (LH-FOF)"),
                ("2026", "ABU Robocon, 2nd runner-up"),
                ("2025", "Bosch Future Mobility Challenge, top 72 teams worldwide"),
                ("2024", "EPICS 6, one of the six best products"),
                ("2023", "Electrical cabinet installation contest, 2nd place"),
            ]),
        ],
        "photo_alt": "Portrait of Dang Nguyen Trung Nguyen",
        "fig": "Vehicle built for the Bosch Future Mobility Challenge 2025",
    },
    "vi": {
        "lang": "vi",
        "name": "Đặng Nguyễn Trung Nguyên",
        "role": "Kỹ sư điều khiển và tự động hóa, robot và thị giác máy tính",
        "lbl_email": "Email", "lbl_phone": "Điện thoại", "lbl_loc": "Nơi ở",
        "email": "dangnguyentrungnguyen49@gmail.com",
        "phone": "0974 534 726",
        "loc": "Đồng Nai, Việt Nam",
        "h_summary": "Giới thiệu",
        "summary": "Kỹ sư điều khiển và tự động hóa (tốt nghiệp loại Giỏi, GPA 8,17/10). Sở trường là lập trình điều khiển và giao tiếp giữa các thiết bị, có kinh nghiệm nhận diện đối tượng bằng YOLO trên xe tự hành và robot thi đấu. Đam mê robot, xử lý ảnh và AI.",
        "h_edu": "Học vấn",
        "edu": [{
            "title": "Bằng Kỹ sư, Công nghệ kỹ thuật điều khiển và tự động hóa",
            "org": "Trường Đại học Lạc Hồng, Đồng Nai (chương trình đạt chuẩn AUN-QA)",
            "date": "07/2026",
            "bullets": ["Tốt nghiệp loại Giỏi. GPA 8,17/10."],
        }],
        "h_proj": "Dự án",
        "proj": [
            {
                "title": "Robocon 2026, đội LH-FOF (Fist of Fury)",
                "org": "Vô địch Việt Nam. Á quân thứ hai (2nd runner-up) tại ABU Robocon 2026, Hồng Kông.",
                "date": "2026, năm 4",
                "bullets": [
                    "Viết code di chuyển cơ bản, giao tiếp và truyền tín hiệu giữa các thiết bị, và di chuyển đến vị trí chỉ định cho robot R1.",
                    "Thiết kế và lập trình màn hình cảm ứng của robot, kết nối qua USART.",
                    "Tại ABU Robocon, cải tiến giao thức truyền thông và phụ trách hậu cần cho đội.",
                ],
            },
            {
                "title": "Xe tự hành tỉ lệ 1/10, Bosch Future Mobility Challenge 2025",
                "org": "Nhóm năm người và một người hướng dẫn. Vào bán kết, nằm trong 72 đội hàng đầu thế giới.",
                "date": "2025, năm 3",
                "bullets": [
                    "Lập trình điều khiển xe. Góc lái được tính từ nhận diện làn đường (HSV, vùng quan tâm, tách cạnh Canny, biến đổi Hough) và làm mượt bằng bộ lọc trung bình trượt mũ.",
                    "Thiết lập YOLOv5 nhận diện biển báo, người đi bộ, xe và giao lộ. Huấn luyện trên khoảng 1.500 ảnh tự thu thập và gán nhãn; nhận diện đúng khoảng 90% khi chạy thử trên đường thật.",
                    "Công nghệ: ROS, mô phỏng Gazebo, Jetson Nano, Raspberry Pi 5, giao tiếp serial với board động cơ và servo.",
                ],
            },
                     {
                "title": "EPICS 6, dự án kỹ thuật phục vụ cộng đồng",
                "org": "Vào vòng chung kết. LHU Team 2 là một trong sáu sản phẩm tốt nhất.",
                "date": "2024, năm 2",
                "bullets": [
                    "Lập trình và thuyết trình cho Farmer-Support, drone phun thuốc dạng mô-đun cho cây bưởi, với phương pháp định vị mới và mô hình phân loại cây, nhận diện bệnh.",
                ],
            },
            {
                "title": "EPICS 5, dự án kỹ thuật phục vụ cộng đồng",
                "org": "Vào vòng chung kết.",
                "date": "2023, năm 1",
                "bullets": [
                    "Thành viên hỗ trợ nhóm Seven Stars, làm đế bình nước thông minh (nhắc uống nước, báo mực nước, đun nóng) với giá khoảng một phần ba các bình thông minh tương tự. Giới thiệu sản phẩm cho giám khảo bằng tiếng Anh.",
                ],
            },
        ],
        "h_pub": "Công bố khoa học",
        "pub": {
            "authors": "Cao Thế Vinh, Nguyễn Thanh Đệ, <b>Đặng Nguyễn Trung Nguyên</b>, Trương Duy Thanh Nhàn, Lê Tiến Lộc.",
            "title": "Ứng dụng công nghệ xử lý ảnh và mô hình học sâu phát triển xe tự lái.",
            "venue": "<i>Tạp chí Khoa học Lạc Hồng</i>, 2025, 15(1), 91–94. ISSN 2525-2186.",
        },
        "h_exp": "Kinh nghiệm",
        "exp": [{
            "title": "Thực tập sinh, Jidoka (cử đến công ty CTC, ngành vải)",
            "org": "",
            "date": "2 tháng",
            "bullets": [
                "Phiên dịch Việt–Anh cho chuyên gia nước ngoài trong quá trình lắp đặt máy thủy lực.",
                "Hoàn thành đấu dây từ máy đến tủ điện.",
            ],
        }],
        "side": [
            ("Kỹ năng", [
                ("Lập trình", "Python, C"),
                ("Robot", "ROS, Gazebo, YOLOv5"),
                ("Nhúng", "Vi điều khiển, USART và serial, Jetson Nano, Raspberry Pi"),
                ("Công nghiệp", "PLC, đấu dây tủ điện"),
                ("CAD", "SolidWorks"),
            ]),
            ("Ngôn ngữ", [
                ("Tiếng Anh", "Trung cấp bậc cao (B2)"),
            ]),
            ("Chứng chỉ", [
                ("CSWA", "SOLIDWORKS Design Associate, 05/2026"),
                ("IELTS Academic", "6.0 overall (L 6.0, R 6.0, W 5.5, S 5.5), 10/2026"),
                ("EnglishWorks", "Khóa tiếng Anh chuyên ngành STEM và học bổng, 2024"),
                ("EPICS", "Giấy chứng nhận thành tích của ASU và Dow Vietnam, 2023 đến 24"),
            ]),
            ("Giải thưởng", [
                ("2026", "Vô địch Robocon Việt Nam (LH-FOF)"),
                ("2026", "ABU Robocon, á quân thứ hai (2nd runner-up)"),
                ("2025", "Bosch Future Mobility Challenge, top 72 đội thế giới"),
                ("2024", "EPICS 6, một trong sáu sản phẩm tốt nhất"),
                ("2023", "Cuộc thi lắp đặt tủ điện, giải nhì"),
            ]),
        ],
        "photo_alt": "Ảnh chân dung Đặng Nguyễn Trung Nguyên",
        "fig": "Xe thi đấu Bosch Future Mobility Challenge 2025",
    },
}

CSS = """
@import url('fonts/fonts.css');
:root{--ink:#12202B;--blue:#0E4A7B;--muted:#4C5B67;--hair:#C5D0D9;}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#fff}
body{font-family:'Barlow',sans-serif;font-weight:400;font-size:9.2pt;line-height:1.36;color:var(--ink);width:210mm;height:297mm;position:relative;
  -webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{position:absolute;inset:7mm;border:0.45mm solid var(--ink);padding:6mm 6mm 5mm}
b{font-weight:600}
i{font-style:italic}

/* title block */
.tb{display:grid;grid-template-columns:27mm 1fr;grid-template-rows:auto auto;border:0.35mm solid var(--ink)}
.tb-name{grid-column:2;grid-row:1;padding:3.2mm 4mm 2.6mm;border-bottom:0.25mm solid var(--ink)}
h1{font-family:'Barlow Condensed',sans-serif;font-weight:700;font-size:29pt;line-height:1.02;letter-spacing:0.005em}
.role{margin-top:1.4mm;font-size:10.4pt;font-weight:500;color:var(--blue)}
.tb-photo{grid-column:1;grid-row:1 / span 2;border-right:0.25mm solid var(--ink);position:relative;overflow:hidden}
.tb-photo img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 20%}
.tb-cells{grid-column:2;grid-row:2;display:grid;grid-template-columns:1.55fr 0.95fr 0.9fr}
.cell{padding:1.5mm 4mm 1.6mm;border-right:0.25mm solid var(--ink);min-width:0}
.cell:last-child{border-right:0}
.cell small{display:block;font-size:7.3pt;font-weight:500;color:var(--blue);line-height:1.2}
.cell span{font-size:9.3pt;font-weight:500;overflow-wrap:anywhere}

/* body grid */
.body{display:grid;grid-template-columns:51mm 1fr;gap:0 6mm;margin-top:5mm}
.main{min-width:0}
.side{min-width:0;border-right:0.25mm solid var(--hair);padding-right:4.5mm}
h2{font-weight:600;font-size:11.4pt;color:var(--blue);display:flex;align-items:center;gap:2.4mm;margin:0 0 1.6mm}
h2::after{content:"";flex:1;border-top:0.25mm solid var(--blue);transform:translateY(0.2mm)}
.side h2::after{display:none}
.sec{margin-bottom:3.7mm}
.sec:last-child{margin-bottom:0}
.summary{font-size:9.3pt;line-height:1.4}
.entry{margin-bottom:2.3mm}
.entry:last-child{margin-bottom:0}
.e-head{display:flex;justify-content:space-between;gap:3mm;align-items:baseline}
.e-title{font-weight:600;font-size:9.8pt}
.e-date{font-size:8.8pt;color:var(--muted);white-space:nowrap}
.e-org{color:var(--muted);font-size:9.1pt}
ul{list-style:none;margin-top:0.8mm}
li{position:relative;padding-left:3.2mm;margin-bottom:0.55mm}
li::before{content:"";position:absolute;left:0.2mm;top:1.9mm;width:1.2mm;height:0.28mm;background:var(--blue)}
.pub{font-size:9pt;line-height:1.42}
.pub .t{font-weight:500}

/* sidebar key/value */
.kv{margin-bottom:0}
.kv-row{padding:1.3mm 0;border-top:0.2mm solid var(--hair)}
.kv-row:first-child{border-top:0;padding-top:0}
.kv-k{display:block;font-size:8pt;font-weight:600;color:var(--blue);line-height:1.25}
.fig{margin-top:1mm}
.fig img{display:block;width:100%;aspect-ratio:51/42;object-fit:cover;object-position:50% 52%;border:0.25mm solid var(--ink)}
.fig figcaption{margin-top:1mm;font-size:7.6pt;color:var(--muted);line-height:1.25}
.kv-v{display:block;font-size:9pt;line-height:1.3}
"""

def entry_html(e):
    org = f'<div class="e-org">{e["org"]}</div>' if e.get("org") else ""
    lis = "".join(f"<li>{b}</li>" for b in e["bullets"])
    return (f'<div class="entry"><div class="e-head"><span class="e-title">{e["title"]}</span>'
            f'<span class="e-date">{e["date"]}</span></div>{org}<ul>{lis}</ul></div>')

def build(c):
    side = ""
    for head, rows in c["side"]:
        r = "".join(f'<div class="kv-row"><span class="kv-k">{k}</span><span class="kv-v">{v}</span></div>' for k, v in rows)
        side += f'<section class="sec"><h2>{head}</h2><div class="kv">{r}</div></section>'
    pub = c["pub"]
    return f"""<!doctype html><html lang="{c['lang']}"><head><meta charset="utf-8">
<title>{c['name']} - CV</title><style>{CSS}</style></head><body>
<div class="sheet">
<header class="tb">
  <div class="tb-name"><h1>{c['name']}</h1><p class="role">{c['role']}</p></div>
  <div class="tb-photo"><img src="assets/portrait.jpg" alt="{c['photo_alt']}"></div>
  <div class="tb-cells">
    <div class="cell"><small>{c['lbl_email']}</small><span>{c['email']}</span></div>
    <div class="cell"><small>{c['lbl_phone']}</small><span>{c['phone']}</span></div>
    <div class="cell"><small>{c['lbl_loc']}</small><span>{c['loc']}</span></div>
  </div>
</header>
<div class="body">
  <aside class="side">{side}</aside>
  <main class="main">
    <section class="sec"><h2>{c['h_summary']}</h2><p class="summary">{c['summary']}</p></section>
    <section class="sec"><h2>{c['h_edu']}</h2>{''.join(entry_html(e) for e in c['edu'])}</section>
    <section class="sec"><h2>{c['h_proj']}</h2>{''.join(entry_html(e) for e in c['proj'])}</section>
    <section class="sec"><h2>{c['h_pub']}</h2><p class="pub">{pub['authors']} <span class="t">{pub['title']}</span> {pub['venue']}</p></section>
    <section class="sec"><h2>{c['h_exp']}</h2>{''.join(entry_html(e) for e in c['exp'])}</section>
  </main>
</div>
</div></body></html>"""

def main():
    langs = sys.argv[1:] or ["en", "vi"]
    out = ROOT / "out"; out.mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        for lg in langs:
            h = ROOT / f"cv-{lg}.html"
            h.write_text(build(CONTENT[lg]), encoding="utf-8")
            pg = b.new_page()
            pg.goto(h.as_uri()); pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            name = "CV_DangNguyenTrungNguyen_EN.pdf" if lg == "en" else "CV_DangNguyenTrungNguyen_VI.pdf"
            pg.pdf(path=str(out / name), format="A4", print_background=True, prefer_css_page_size=True)
            pg.close()
            print("wrote", out / name)
        b.close()

if __name__ == "__main__":
    main()
