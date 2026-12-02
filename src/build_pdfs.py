"""Build the 4 updated Exam & Solution PDFs using Chrome/Edge headless + native MathML + SVG."""
import os
import subprocess
from pathlib import Path
from pypdf import PdfReader

from exam_data_set1 import SET1_META, get_set1_questions
from exam_data_set2 import SET2_META, get_set2_questions
from exam_data_set3 import SET3_META, get_set3_questions

ROOT = Path(r"d:\try app\phy10302")
BUILD_DIR = ROOT / "build"
BUILD_DIR.mkdir(parents=True, exist_ok=True)

CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]

def find_browser() -> str:
    for p in CHROME_CANDIDATES:
        if Path(p).exists():
            return p
    raise RuntimeError("No Chrome or Edge executable found.")

COMMON_CSS = """
@page {
  size: A4 portrait;
  margin: 13mm 14mm 15mm 14mm;
  @bottom-center {
    content: counter(page) " / " counter(pages);
    font-family: 'Leelawadee UI', 'Tahoma', sans-serif;
    font-size: 8.5pt;
    color: #64748b;
  }
}
* { box-sizing: border-box; }
body {
  margin: 0;
  padding: 0;
  font-family: 'Leelawadee UI', 'Tahoma', 'Segoe UI', sans-serif;
  font-size: 10pt;
  line-height: 1.48;
  color: #0f172a;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
}
math {
  font-family: 'Cambria Math', 'STIX Two Math', 'Times New Roman', serif;
  font-size: 10.6pt;
}
math[display="block"] {
  font-size: 11pt;
  margin: 4px 0;
}
.badge {
  display: inline-block;
  font-size: 7.5pt;
  font-weight: 700;
  letter-spacing: 0.4px;
  padding: 2px 8px;
  border-radius: 999px;
  color: #ffffff;
  vertical-align: middle;
}
.badge-ORIGINAL { background: #15803d; }
.badge-MODIFIED { background: #b45309; }
.badge-NEW { background: #1d4ed8; }
.badge-TUTORIAL { background: #6d28d9; }
.badge-TUTORIAL-1 { background: #6d28d9; }
.badge-star { background: #0f766e; margin-left: 3px; }
"""

EXAM_CSS = COMMON_CSS + """
.page-sheet {
  display: flex;
  flex-direction: column;
  height: 266mm;
  gap: 4.5mm;
  page-break-after: always;
}
.page-sheet:last-child {
  page-break-after: auto;
}
.exam-header {
  border-bottom: 1.5px solid #cbd5e1;
  padding-bottom: 5px;
}
.exam-title {
  font-size: 14pt;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 2px 0;
}
.exam-sub {
  font-size: 9pt;
  color: #475569;
  margin: 0 0 6px 0;
}
.meta-row {
  display: flex;
  justify-content: space-between;
  font-size: 9.2pt;
  color: #1e293b;
  margin-bottom: 6px;
}
.instr-box {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 5px 9px;
  font-size: 8.3pt;
  line-height: 1.42;
  color: #334155;
}
.q-card {
  flex: 1 1 0;
  display: flex;
  flex-direction: column;
  border: 1px solid #94a3b8;
  border-radius: 6px;
  overflow: hidden;
  background: #ffffff;
}
.q-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #f1f5f9;
  border-bottom: 1px solid #cbd5e1;
  padding: 4px 10px;
}
.q-head-left {
  display: flex;
  align-items: center;
  gap: 6px;
}
.q-num {
  font-weight: 700;
  font-size: 10.5pt;
  color: #0f172a;
}
.q-src {
  font-size: 8.2pt;
  color: #475569;
}
.q-body {
  padding: 6px 11px 4px 11px;
  display: flex;
  gap: 10px;
  align-items: flex-start;
}
.q-prompt {
  flex: 1;
}
.q-prompt p {
  margin: 0 0 4px 0;
}
.q-svg {
  flex-shrink: 0;
}
.subq-row {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  align-items: center;
}
.work-label {
  border-top: 1px dashed #cbd5e1;
  padding: 2px 11px 0 11px;
  font-size: 8pt;
  color: #64748b;
}
.work-lines {
  flex: 1;
  margin: 2px 11px 6px 11px;
  background-image: repeating-linear-gradient(
    to bottom,
    transparent 0px,
    transparent 19px,
    #e2e8f0 19px,
    #e2e8f0 20px
  );
}
"""

SOL_CSS = COMMON_CSS + """
.sol-header {
  border-bottom: 2px solid #1e293b;
  padding-bottom: 6px;
  margin-bottom: 10px;
}
.sol-title {
  font-size: 14pt;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 2px 0;
}
.sol-sub {
  font-size: 9pt;
  color: #475569;
  margin: 0;
}
.sol-card {
  border: 1px solid #cbd5e1;
  border-radius: 7px;
  margin-bottom: 10px;
  overflow: hidden;
  background: #ffffff;
}
.sol-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #f1f5f9;
  border-bottom: 1px solid #cbd5e1;
  padding: 5px 10px;
  break-after: avoid;
}
.sol-head-left {
  display: flex;
  align-items: center;
  gap: 6px;
}
.sol-num { font-weight: 700; font-size: 10.5pt; }
.sol-src { font-size: 8pt; color: #475569; }
.sol-prompt {
  background: #f8fafc;
  padding: 6px 11px;
  border-bottom: 1px dashed #cbd5e1;
  font-size: 9.4pt;
  display: flex;
  gap: 10px;
  align-items: flex-start;
  break-inside: avoid;
  break-after: avoid;
}
.sol-prompt p { margin: 0 0 3px 0; }
.sol-tech {
  font-size: 8.4pt;
  color: #1d4ed8;
  background: #eff6ff;
  border-bottom: 1px solid #dbeafe;
  padding: 3px 11px;
  font-weight: 600;
  break-after: avoid;
}
.sol-body {
  padding: 7px 11px;
  font-size: 9.4pt;
}
.sol-body p { margin: 3px 0; }
.sol-list { margin: 4px 0; padding-left: 18px; }
.sol-list li { margin-bottom: 3px; }
.math-block {
  margin: 4px 0;
  padding: 2px 6px;
  overflow-x: auto;
  break-inside: avoid;
}
.ans-box {
  margin-top: 6px;
  padding: 5px 10px;
  background: #ecfdf5;
  border: 1px solid #6ee7b7;
  border-radius: 5px;
  font-size: 9.5pt;
  color: #064e3b;
  break-inside: avoid;
}
.num-table {
  border-collapse: collapse;
  margin: 5px auto;
  font-size: 8.6pt;
  break-inside: avoid;
}
.num-table th, .num-table td {
  border: 1px solid #cbd5e1;
  padding: 3px 8px;
  text-align: center;
}
.num-table th {
  background: #f1f5f9;
  font-weight: 700;
}
.subq-row {
  display: flex;
  flex-wrap: wrap;
  gap: 14px;
  align-items: center;
}
"""

def _badges_html(q: dict) -> str:
    star = '<span class="badge badge-star">✱</span>' if q.get("star") else ""
    return f'<span class="badge badge-{q["tag"]}">{q["tag"]}</span>{star}'

def build_exam_html(meta: dict, questions: list[dict]) -> str:
    header_html = f"""
    <div class="exam-header">
      <div class="exam-title">{meta["title"]}</div>
      <div class="exam-sub">{meta["subtitle"]}</div>
      <div class="meta-row">
        <span>ชื่อ-สกุล: ___________________________________</span>
        <span>รหัสนักศึกษา: _____________________</span>
        <span>คะแนน: ______ / {meta["total_score"]}</span>
      </div>
      <div class="instr-box">
        <strong>คำชี้แจง:</strong> ข้อเขียน แสดงวิธีทำทุกข้อ ห้ามใช้เครื่องคิดเลข ตอบเป็นค่าแน่นอน (เช่น ln 2, π) ยกเว้นข้อที่สั่งให้ประมาณค่า · {meta["time_note"]}<br/>
        <strong>ป้ายกำกับ:</strong> {meta.get("legend", "ORIGINAL = โจทย์ต้นฉบับจากเอกสารติว · MODIFIED = ดัดแปลงจากเอกสารติว · NEW = สร้างใหม่ · TUTORIAL = โจทย์ติวเพิ่มเติม · ✱ = ต้นฉบับไม่มีวิธีทำ")}
      </div>
    </div>
    """

    pages_html = []
    for idx in range(0, len(questions), 2):
        pair = questions[idx:idx + 2]
        cards = []
        for q in pair:
            svg_part = f'<div class="q-svg">{q["svg"]}</div>' if q.get("svg") else ""
            cards.append(f"""
            <div class="q-card">
              <div class="q-head">
                <div class="q-head-left">
                  <span class="q-num">ข้อ {q["num"]}</span>
                  {_badges_html(q)}
                </div>
                <span class="q-src">{q["source"]}</span>
              </div>
              <div class="q-body">
                <div class="q-prompt">{q["prompt"]}</div>
                {svg_part}
              </div>
              <div class="work-label">วิธีทำ</div>
              <div class="work-lines"></div>
            </div>
            """)
        top = header_html if idx == 0 else ""
        pages_html.append(f'<div class="page-sheet">{top}{"".join(cards)}</div>')

    return f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8"/>
<title>{meta["title"]}</title>
<style>{EXAM_CSS}</style>
</head>
<body>
{"".join(pages_html)}
</body>
</html>"""

def build_solutions_html(meta: dict, questions: list[dict]) -> str:
    cards = []
    for q in questions:
        cards.append(f"""
        <div class="sol-card">
          <div class="sol-head">
            <div class="sol-head-left">
              <span class="sol-num">ข้อ {q["num"]}</span>
              {_badges_html(q)}
            </div>
            <span class="sol-src">{q["source"]}</span>
          </div>
          <div class="sol-prompt">
            <div style="flex:1">{q["prompt"]}</div>
          </div>
          <div class="sol-tech">เทคนิคที่ใช้: {q["technique"]}</div>
          <div class="sol-body">
            {q["solution"]}
            <div class="ans-box"><strong>คำตอบ:</strong> {q["answer"]}</div>
          </div>
        </div>
        """)

    return f"""<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8"/>
<title>{meta["sol_title"]}</title>
<style>{SOL_CSS}</style>
</head>
<body>
  <div class="sol-header">
    <div class="sol-title">{meta["sol_title"]}</div>
    <div class="sol-sub">{meta["sol_subtitle"]}</div>
  </div>
  {"".join(cards)}
</body>
</html>"""

def render_pdf(browser: str, html_path: Path, pdf_path: Path):
    if pdf_path.exists():
        pdf_path.unlink()
    url = html_path.resolve().as_uri()
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if not pdf_path.exists() or pdf_path.stat().st_size == 0:
        raise RuntimeError(f"Failed to generate {pdf_path}: {res.stderr}")
    reader = PdfReader(str(pdf_path))
    print(f"Generated {pdf_path.name}: {len(reader.pages)} pages, {pdf_path.stat().st_size:,} bytes")

def main():
    browser = find_browser()
    print(f"Using browser: {browser}")

    jobs = [
        ("Set1_Updated.html", build_exam_html(SET1_META, get_set1_questions()), ROOT / "MTH10102_Exam3_Set1_Updated.pdf"),
        ("Set1_Solutions.html", build_solutions_html(SET1_META, get_set1_questions()), ROOT / "MTH10102_Exam3_Set1_Solutions.pdf"),
        ("Set2_Updated.html", build_exam_html(SET2_META, get_set2_questions()), ROOT / "MTH10102_Exam3_Set2_Updated.pdf"),
        ("Set2_Solutions.html", build_solutions_html(SET2_META, get_set2_questions()), ROOT / "MTH10102_Exam3_Set2_Solutions.pdf"),
        ("Set3_Complete.html", build_exam_html(SET3_META, get_set3_questions()), ROOT / "MTH10102_Exam3_Set3_Complete.pdf"),
        ("Set3_Solutions.html", build_solutions_html(SET3_META, get_set3_questions()), ROOT / "MTH10102_Exam3_Set3_Solutions.pdf"),
    ]

    for html_name, html_content, pdf_path in jobs:
        html_path = BUILD_DIR / html_name
        html_path.write_text(html_content, encoding="utf-8")
        render_pdf(browser, html_path, pdf_path)

if __name__ == "__main__":
    main()
