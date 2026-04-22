from pathlib import Path
from docling.document_converter import DocumentConverter

INPUT_DIR = Path("input_files")
OUTPUT_DIR = Path("output_md")
OUTPUT_DIR.mkdir(exist_ok=True)

converter = DocumentConverter()
files = list(INPUT_DIR.glob("*.*"))

if not files:
    print("ไม่พบไฟล์ใน input_files/")
    exit()

print(f"พบไฟล์ทั้งหมด {len(files)} ไฟล์\n")

success, partial, failed = [], [], []

for i, result in enumerate(converter.convert_all(files, raises_on_error=False), 1):
    name = result.input.file.name
    status = result.status.name
    print(f"[{i}/{len(files)}] {name} → {status}")

    if status == "SUCCESS":
        out_path = OUTPUT_DIR / f"{result.input.file.stem}.md"
        out_path.write_text(result.document.export_to_markdown(), encoding="utf-8")

        # ตรวจสอบเบื้องต้น: นับจำนวนบรรทัดที่ได้
        lines = out_path.read_text(encoding="utf-8").splitlines()
        print(f"         ✓ บันทึกแล้ว ({len(lines)} บรรทัด) → {out_path.name}")
        success.append(name)

    elif status == "PARTIAL_SUCCESS":
        out_path = OUTPUT_DIR / f"{result.input.file.stem}.md"
        out_path.write_text(result.document.export_to_markdown(), encoding="utf-8")
        errors = [e.error_message for e in result.errors]
        print(f"         ⚠ แปลงได้บางส่วน: {'; '.join(errors)}")
        partial.append((name, errors))

    else:
        print(f"         ✗ แปลงไม่สำเร็จ")
        failed.append(name)

# Summary report
print(f"""
{'='*50}
สรุปผล
{'='*50}
✓ สำเร็จ       : {len(success)} ไฟล์
⚠ บางส่วน     : {len(partial)} ไฟล์
✗ ล้มเหลว     : {len(failed)} ไฟล์
{'='*50}""")

if partial:
    print("ไฟล์ที่แปลงได้บางส่วน:")
    for name, errors in partial:
        print(f"  - {name}: {'; '.join(errors)}")

if failed:
    print("ไฟล์ที่ล้มเหลว:")
    for name in failed:
        print(f"  - {name}")

print(f"\nไฟล์ .md อยู่ที่: {OUTPUT_DIR.resolve()}")
