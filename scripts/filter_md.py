"""
filter_md.py
กรองและจัดโครงสร้าง .md จาก output_md/ → knowledge_base.md
"""

import re
from pathlib import Path

INPUT_DIR = Path("output_md/raw")
OUTPUT_FILE = Path("output_md/knowledge_base.md")

# Section heading ที่ไม่ต้องการ (ตัดทั้ง section)
SKIP_SECTIONS = [
    "สำเนาเรียน", "ส ำเนำเรียน", "สาเนาเรียน",
    "ผู้รับผิดชอบค่าใช้จ่าย",
    "ธนาคารสนับสนุน",
    "ฝ่ายการตลาดบัตรเครดิต", "ฝ่ ายการตลาดบัตรเครดิต",
    "ฝ่ายการตลาด digital", "ฝ่ ายการตลาด digital",
    "ฝ่ายปฏิบัติการ", "ฝ่ ายปฏิบัติการ",
    "ฝ่ายการเงิน", "ฝ่ ายการเงิน",
    "ฝ่ายลูกค้าสัมพันธ์", "ฝ่ ายลูกค้าสัมพันธ์",
    "ฝ่ายทะเบียนสมาชิก", "ฝ่ ายทะเบียนสมาชิก",
    "ฝ่ายศิลป์", "ฝ่ ายศิลป์", "ฝ่ ายศิลป ์",
    "ฝ่าย corporate promotion", "ฝ่ าย corporate promotion",
    "ฝ่าย m change", "ฝ่ าย m change",
    "ฝ่าย m card", "ฝ่ าย m card",
    "ฝ่าย digital marketing", "ฝ่ ายdigital", "ฝ่ าย digital",
    "ฝ่ายการตลาดและโฆษณา", "ฝ่ ายการตลาดและโฆษณา",
    "ฝ่ายประชาสัมพันธ์", "ฝ่ ายประชาสัมพันธ์",
    "ฝ่ายบริหารสินค้า", "ฝ่ ายบริหารสินค้า",
    "ฝ่ายสมาชิกบัตร", "ฝ่ ายสมาชิกบัตร",
    "ฝ่าย data service", "ฝ่ าย data service",
    "ฝ่าย omni channel", "ฝ่ าย omni channel",
    "ฝ่าย marketing platform", "ฝ่ าย marketing platform",
    "ฝ่าย customer experience", "ฝ่ าย customer experience",
    "ฝ่าย it", "ฝ่ าย it",
    "ฝ่ายพัฒนาระบบ", "ฝ่ ายพัฒนาระบบ",
    "ฝ่ายโฆษณาการตลาด", "ฝ่ ายโฆษณาการตลาด",
    "ฝ่ายบัญชี", "ฝ่ ายบัญชี",
    "office gm",
    "จำนวนสื่อ show card", "จ านวนสื่อ show card",
    "หน้าที่ความรับผิดชอบ",
    "ตัวอย่างสื่อประชาสัมพันธ์", "ตัวอย่าง sms",
    "ตัวอย่างจดหมาย",
    "ผู้ประสานงาน",
    "show card",
]

# บรรทัดที่ไม่ต้องการ (regex pattern)
SKIP_PATTERNS = [
    r"^COST CENTER\s*:",
    r"^PROP\.?\s*CODE\s*:",
    r"^CARD PROMOTION\s*$",
    r"^PROPOSAL\s*(&\s*AMP;|&)\s*FUNCTION ORDER",
    r"^FUNCTION ORDER\s*$",
    r"^FUCNTION ORDER\s*$",
    r"^\.{3,}",                          # ลายเซ็น ......
    r"^\(\s*[ก-๙\w\s\.]+\)\s*$",        # ชื่อในวงเล็บ
    r"^ผู้จัดก[ำา]ร",
    r"^ผจก\.",
    r"^เสนอ\s*[\d\.]*\s*$",
    r"^พิจารณา\s*\.+",
    r"^อนุมัติ\s*(โดย)?\s*\.+",
    r"^จัดท[ำา]\s*โดย\s*\.+",
    r"^Mall\s*\d+\s*:",
    r"^Mer\s*[A-Z]\s*:",
    r"^Center\s*:",
    r"^FN\s*:", r"^AC\s*:", r"^AD\s*:",
    r"^M\s*Card\s*:", r"^Digital\s*:",
    r"^M\s*\d+\s*:",
    r"^EMD/EMQ/EMS\s*:",
    r"^EMP/EMQ/EMS\s*:",
    r"^EMP\s*:", r"^EMQ\s*:", r"^EMS\s*:",
    r"^PAR\s*:", r"^Stand\s*Alone\s*:",
    r"^SPR\s*:",
    r"^<!--\s*image\s*-->",              # image placeholder
    r"^,\s*$",                           # บรรทัดที่มีแค่ comma
    r"^\d+\.\s*$",                       # เลขลำดับโดดๆ
    r"^[▪•]\s*$",                        # bullet โดดๆ
]

# OCR cleanup patterns (search, replace)
OCR_FIXES = [
    (r"&amp;", "&"),
    (r"ำ", "า"),           # sara a OCR artifact
    (r"É", "ี่"),           # Thai OCR artifact
    (r"Í", "ิ์"),
    (r"Ê", "้"),
    (r"Ë", "่"),
    (r" {2,}", " "),
    (r"\r\n", "\n"),
    (r"\r", "\n"),
]


def clean_text(text: str) -> str:
    for pattern, replacement in OCR_FIXES:
        text = re.sub(pattern, replacement, text)
    return text.strip()


def should_skip_section(heading: str) -> bool:
    h = heading.lower().strip()
    return any(skip in h for skip in SKIP_SECTIONS)


def should_skip_line(line: str) -> bool:
    s = line.strip()
    return any(re.match(p, s, re.IGNORECASE) for p in SKIP_PATTERNS)


def is_staff_list_line(line: str) -> bool:
    """ตรวจว่าเป็นบรรทัดรายชื่อพนักงาน"""
    s = line.strip()
    # บรรทัดที่มีแต่ชื่อคนเยอะๆ คั่นด้วย comma
    name_count = len(re.findall(r"คุณ\w+", s))
    return name_count >= 3


def extract_promotion_name(content: str) -> str:
    """ดึงชื่อโปรโมชั่นจาก heading แรกที่มีความหมาย"""
    for line in content.splitlines():
        s = line.strip()
        if s.startswith("##") and len(s) > 5:
            name = s.lstrip("#").strip()
            # ข้าม heading ที่เป็น boilerplate
            skip_words = ["CARD PROMOTION", "PROPOSAL", "FUNCTION ORDER",
                          "FUCNTION", "สำเนา", "หน้าที่"]
            if not any(w.lower() in name.lower() for w in skip_words):
                return clean_text(name)
    return ""


def filter_content(content: str) -> str:
    lines = content.splitlines()
    result = []
    skip_section = False

    for line in lines:
        stripped = line.strip()

        # ตรวจ heading
        if stripped.startswith("#"):
            heading_text = re.sub(r"^#+\s*", "", stripped)
            skip_section = should_skip_section(heading_text)
            if not skip_section:
                result.append(line)
            continue

        if skip_section:
            continue

        if should_skip_line(stripped):
            continue

        if is_staff_list_line(stripped):
            continue

        # ตัด blank line ซ้ำ
        if stripped == "" and result and result[-1].strip() == "":
            continue

        result.append(line)

    return clean_text("\n".join(result))


def build_section(filename: str, content: str) -> str:
    filtered = filter_content(content)
    promo_name = extract_promotion_name(content) or filename.replace(".md", "")

    return f"""---

# {promo_name}

> **ที่มา:** {filename}

{filtered}

"""


def main():
    files = sorted(INPUT_DIR.glob("*.md"))
    # ข้าม knowledge_base.md ตัวเอง
    files = [f for f in files if f.name != "knowledge_base.md"]

    if not files:
        print("ไม่พบไฟล์ .md ใน output_md/")
        return

    print(f"พบ {len(files)} ไฟล์ กำลังประมวลผล...\n")

    with OUTPUT_FILE.open("w", encoding="utf-8") as out:
        out.write("# Knowledge Base - โปรโมชั่น\n\n")
        out.write(f"> รวม {len(files)} รายการ\n\n")

        for i, f in enumerate(files, 1):
            content = f.read_text(encoding="utf-8")
            section = build_section(f.name, content)
            out.write(section)
            print(f"[{i}/{len(files)}] ✓ {f.name}")

    lines = OUTPUT_FILE.read_text(encoding="utf-8").splitlines()
    print(f"\n✅ บันทึกแล้วที่: {OUTPUT_FILE.resolve()} ({len(lines)} บรรทัด)")


if __name__ == "__main__":
    main()
