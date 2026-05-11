"""เมนูอาหารตัวอย่าง พร้อมเวลาทำและระดับความยาก

ระดับความยาก (1-5):
  1 = ง่ายมาก  (เช่น ชาเย็น — ชงแล้วเสิร์ฟ)
  2 = ง่าย
  3 = กลาง
  4 = ยาก
  5 = ยากมาก  (เช่น ต้มยำกุ้ง — วัตถุดิบเยอะ)

เวลาทำ = นาทีโดยประมาณต่อจานเมื่อมีพนักงาน 1 คน
"""

from __future__ import annotations

from pathlib import Path
from urllib.parse import quote

MENU: list[dict] = [
    {"ชื่อ": "ข้าวผัดกุ้ง", "เวลาทำ": 5, "ความยาก": 2, "รูป": "https://picsum.photos/200?shrimpfriedrice"},
    {"ชื่อ": "ผัดไทยกุ้งสด", "เวลาทำ": 7, "ความยาก": 3, "รูป": "https://picsum.photos/200?padthai"},
    {"ชื่อ": "ต้มยำกุ้ง", "เวลาทำ": 10, "ความยาก": 4, "รูป": "https://picsum.photos/200?tomyum"},
    {"ชื่อ": "ข้าวมันไก่", "เวลาทำ": 3, "ความยาก": 1, "รูป": "https://picsum.photos/200?chickenrice"},
    {"ชื่อ": "ก๋วยเตี๋ยวเรือ", "เวลาทำ": 4, "ความยาก": 2, "รูป": "https://picsum.photos/200?boatnoodle"},
    {"ชื่อ": "แกงเขียวหวานไก่", "เวลาทำ": 8, "ความยาก": 3, "รูป": "https://picsum.photos/200?green curry"},
    {"ชื่อ": "ส้มตำไทย", "เวลาทำ": 3, "ความยาก": 1, "รูป": "https://picsum.photos/200?somtam"},
    {"ชื่อ": "ไข่เจียวหมูสับ", "เวลาทำ": 4, "ความยาก": 1, "รูป": "https://picsum.photos/200?omelet"},
    {"ชื่อ": "ผัดกะเพราไข่ดาว", "เวลาทำ": 5, "ความยาก": 2, "รูป": "https://picsum.photos/200?basilrice"},
    {"ชื่อ": "ข้าวหน้าเป็ด", "เวลาทำ": 4, "ความยาก": 2, "รูป": "https://picsum.photos/200?duckrice"},
    {"ชื่อ": "ชาเย็น", "เวลาทำ": 2, "ความยาก": 1, "รูป": "https://picsum.photos/200?thaitea"},
    # ของหวาน
    {"ชื่อ": "ไอศกรีม", "เวลาทำ": 1, "ความยาก": 1, "รูป": "https://picsum.photos/200?icecream"},
    {"ชื่อ": "ขนมปังลูกเกด", "เวลาทำ": 2, "ความยาก": 1, "รูป": "https://picsum.photos/200?raisinbread"},
    {"ชื่อ": "บานอฟฟี", "เวลาทำ": 3, "ความยาก": 2, "รูป": "https://picsum.photos/200?banoffee"},
    {"ชื่อ": "ชูครีม", "เวลาทำ": 2, "ความยาก": 2, "รูป": "https://picsum.photos/200?chouxcream"},
    {"ชื่อ": "เค้ก", "เวลาทำ": 2, "ความยาก": 1, "รูป": "https://picsum.photos/200?cake"},
]


# สีแทนระดับความยาก (เขียว → แดงเข้ม)
_สีตามความยาก = ["16a34a", "84cc16", "f97316", "ef4444", "b91c1c"]

_โฟลเดอร์รูป = Path(__file__).parent / "images"
_นามสกุลรูป = (".jpg", ".jpeg", ".png", ".webp")


def _หาไฟล์รูป(ชื่อ: str) -> str | None:
    for ext in _นามสกุลรูป:
        path = _โฟลเดอร์รูป / f"{ชื่อ}{ext}"
        if path.exists():
            return str(path)
    return None


def _url_placeholder(ชื่อ: str, ความยาก: int) -> str:
    สี = _สีตามความยาก[max(0, min(ความยาก, 5)) - 1]
    return f"https://placehold.co/400x250/{สี}/ffffff?text={quote(ชื่อ)}"


def _โหลดรูปจาก_sheet() -> dict[str, str]:
    """ดึง URL รูปจาก Menu sheet — silent fail ถ้าไม่ได้เชื่อม/รัน outside Streamlit"""
    try:
        from data.sheets import load_menu_images_from_sheet
        return load_menu_images_from_sheet()
    except Exception:
        return {}


_รูปจาก_sheet = _โหลดรูปจาก_sheet()

for _item in MENU:
    ชื่อ = _item["ชื่อ"]
    _item["รูป"] = (
        _รูปจาก_sheet.get(ชื่อ)
        or _หาไฟล์รูป(ชื่อ)
        or _url_placeholder(ชื่อ, _item["ความยาก"])
    )


def ชื่อเมนูทั้งหมด() -> list[str]:
    return [item["ชื่อ"] for item in MENU]


def หาเมนู(ชื่อ: str) -> dict | None:
    for item in MENU:
        if item["ชื่อ"] == ชื่อ:
            return item
    return None