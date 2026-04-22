# คู่มือ Setup Docling บน Windows

## ขั้นตอนที่ 1: ติดตั้ง dependencies

```bash
cd d:\Files\Learn\docling
uv sync --all-extras --no-extra tesserocr
```

> `--no-extra tesserocr` เพราะ `tesserocr` ต้องการ Tesseract header/lib files
> ที่ไม่มีใน Windows installer และไม่จำเป็นสำหรับการแปลงไฟล์เป็น `.md`

รอจนติดตั้งเสร็จ (อาจใช้เวลาสักครู่)

---

## ขั้นตอนที่ 2: ตรวจสอบว่า docling พร้อมใช้งาน

```bash
uv run python -c "import docling; print('docling OK')"
```

ผลลัพธ์ที่ถูกต้อง:
```
docling OK
```

---

## ขั้นตอนที่ 3: แปลงไฟล์เป็น Markdown

1. วางไฟล์ที่ต้องการแปลง (PDF, DOCX, PPTX ฯลฯ) ไว้ใน:
   ```
   d:\Files\Learn\docling\input_files\
   ```

2. รันสคริปต์:
   ```bash
   uv run python convert_to_md.py
   ```

3. ไฟล์ `.md` จะอยู่ใน:
   ```
   d:\Files\Learn\docling\output_md\
   ```

---

## หมายเหตุ

| ปัญหา | วิธีแก้ |
|-------|---------|
| `tesserocr` build ล้มเหลว | ใช้ `--no-extra tesserocr` |
| ต้องการ OCR สำหรับ PDF สแกน | docling ใช้ `rapidocr` หรือ `easyocr` แทนได้ |
