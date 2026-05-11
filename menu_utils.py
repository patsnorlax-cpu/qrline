import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import streamlit as st
from data.menu import ชื่อเมนูทั้งหมด, หาเมนู

def ตั้งค่าเริ่มต้น():
    if "หน้าร้าน" not in st.session_state:
        st.session_state.หน้าร้าน = []
    if "เดลิเวอรี่" not in st.session_state:
        st.session_state.เดลิเวอรี่ = []
    if "เลขคิวถัดไป" not in st.session_state:
        st.session_state.เลขคิวถัดไป = 1
    if "คิวเสร็จแล้ว" not in st.session_state:
        st.session_state.คิวเสร็จแล้ว = []

def หน้าแรก():
    st.title("QR-Line")
    st.subheader("ระบบจัดการคิวร้านอาหารที่เป็นธรรมกับทุกคน")
    st.write("QR-Line รวมคิวจากหน้าร้านและเดลิเวอรี่ ให้ลูกค้าดูสถานะคิวได้แบบเรียลไทม์ผ่าน QR Code")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("คิว กินที่ร้าน", len(st.session_state.หน้าร้าน))
    c2.metric("คิว เดลิเวอรี่", len(st.session_state.เดลิเวอรี่))
    c3.metric("เมนูทั้งหมด", len(ชื่อเมนูทั้งหมด()))
    c4.metric("เลขคิวถัดไป", st.session_state.เลขคิวถัดไป)
    st.divider()
    st.info("ดูเมนูด้านข้าง → เลือกหน้าที่อยากเข้า")

def หน้าลูกค้า():
    st.title("🍜 สถานะคิวของคุณ")
    if not st.session_state.หน้าร้าน and not st.session_state.เดลิเวอรี่:
        st.info("ยังไม่มีคิวในระบบ — ไปที่หน้าพนักงานเพื่อทดลองเพิ่มคิว")
        return
    เลขคิวข้อความ = st.text_input("กรอกเลขคิวของคุณ", placeholder="เช่น 1, 2, 3")
    if เลขคิวข้อความ and เลขคิวข้อความ.isdigit():
        เลขคิว = int(เลขคิวข้อความ)
        คิวของฉัน = None
        ตำแหน่ง = None
        ประเภท = None
        # ตรวจสอบในคิวหน้าร้าน
        for i, order in enumerate(st.session_state.หน้าร้าน, start=1):
            if order["เลข"] == เลขคิว:
                คิวของฉัน = order
                ตำแหน่ง = i
                ประเภท = "กินที่ร้าน"
                break
        # ถ้าไม่พบ ตรวจสอบในเดลิเวอรี่
        if คิวของฉัน is None:
            for i, order in enumerate(st.session_state.เดลิเวอรี่, start=1):
                if order["เลข"] == เลขคิว:
                    คิวของฉัน = order
                    ตำแหน่ง = i
                    ประเภท = "เดลิเวอรี่"
                    break
        if คิวของฉัน is None:
            # ตรวจสอบว่าคิวเสร็จแล้วหรือไม่
            for completed_order in st.session_state.คิวเสร็จแล้ว:
                if completed_order["เลข"] == เลขคิว:
                    st.success(f"คิวเลข {เลขคิว} เสร็จแล้ว")
                    return
            st.warning(f"ไม่พบคิวเลข {เลขคิว}")
            return
        c1, c2 = st.columns([2, 1])
        with c1:
            st.metric("คุณอยู่ลำดับที่", f"{ตำแหน่ง}")
            st.write(f"**เมนู:** {คิวของฉัน['เมนู']}")
            st.write(f"**ประเภท:** {ประเภท}")
            เมนู_info = หาเมนู(คิวของฉัน["เมนู"])
            เวลารอ = (ตำแหน่ง - 1) * เมนู_info["เวลาทำ"]
            st.info(f"รอประมาณ {เวลารอ} นาที")
        with c2:
            st.image(เมนู_info["รูป"])
        st.button("🔊 ฟังสถานะคิว", disabled=True, help="จะทำงานใน session 10")

def หน้าพนักงาน():
    st.title("👨‍🍳 พนักงาน — รับออเดอร์")
    with st.form("เพิ่มคิว", clear_on_submit=True):
        ชื่อลูกค้า = st.text_input("ชื่อลูกค้า")
        เมนู = st.selectbox("เมนู", ชื่อเมนูทั้งหมด())
        ประเภท = st.radio("ประเภท", ["กินที่ร้าน", "เดลิเวอรี่"])
        if st.form_submit_button("เพิ่มเข้าคิว"):
            if ชื่อลูกค้า:
                รายการใหม่ = {
                    "เลข": st.session_state.เลขคิวถัดไป,
                    "ชื่อ": ชื่อลูกค้า,
                    "เมนู": เมนู,
                }
                if ประเภท == "กินที่ร้าน":
                    st.session_state.หน้าร้าน.append(รายการใหม่)
                else:
                    st.session_state.เดลิเวอรี่.append(รายการใหม่)
                st.session_state.เลขคิวถัดไป += 1
                st.success(f"เพิ่ม {ชื่อลูกค้า} เข้าคิวแล้ว")
            else:
                st.warning("กรุณาใส่ชื่อลูกค้า")
    
    st.divider()
    
    # st.tabs สำหรับแสดงคิว
    แท็บ_หน้าร้าน, แท็บ_เดลิเวอรี่ = st.tabs([
        f"🍜 กินที่ร้าน ({len(st.session_state.หน้าร้าน)})",
        f"🛵 เดลิเวอรี่ ({len(st.session_state.เดลิเวอรี่)})",
    ])
    
    def แสดงคิว(คิว, ป้าย):
        if not คิว:
            st.info(f"ยังไม่มีคิว{ป้าย}")
            return
        for i, order in enumerate(คิว):
            c1, c2, c3, c4 = st.columns([1, 2, 2, 1])
            c1.write(f"**#{order['เลข']}**")
            c2.write(f"{order['ชื่อ']}")
            c3.write(f"{order['เมนู']}")
            if c4.button("เสร็จ", key=f"{ป้าย}_เสร็จ_{order['เลข']}"):
                completed_order = คิว.pop(i)
                st.session_state.คิวเสร็จแล้ว.append(completed_order)
                st.rerun()
    
    with แท็บ_หน้าร้าน:
        แสดงคิว(st.session_state.หน้าร้าน, "กินที่ร้าน")
    
    with แท็บ_เดลิเวอรี่:
        แสดงคิว(st.session_state.เดลิเวอรี่, "เดลิเวอรี่")

def หน้าจอร้าน():
    st.title("📺 หน้าจอร้าน (Public Monitor)")
    st.write("แสดงบนทีวีในร้านให้ลูกค้าเห็นคิว กินที่ร้าน")
    if st.session_state.หน้าร้าน:
        ถัดไป = st.session_state.หน้าร้าน[0]
        st.markdown(
            f"<h1 style='text-align:center; font-size:6rem; color:#16a34a;'>"
            f"คิว #{ถัดไป['เลข']}</h1>",
            unsafe_allow_html=True,
        )
        st.markdown(
            f"<h3 style='text-align:center;'>{ถัดไป['ชื่อ']} — {ถัดไป['เมนู']}</h3>",
            unsafe_allow_html=True,
        )
    else:
        st.info("ยังไม่มีคิว กินที่ร้าน")
    st.caption("⏳ หน้านี้จะทำเป็นจริง (auto-refresh + font ใหญ่) ในครั้งที่ 9")

def หน้า_Admin():
    st.title("🔐 Admin Panel")
    st.caption("⏳ หน้านี้จะทำเต็มในครั้งที่ 10 (login + call next + voice)")
    st.metric("คิวทั้งหมดวันนี้", st.session_state.เลขคิวถัดไป - 1)
    st.metric("คิวรออยู่", len(st.session_state.หน้าร้าน) + len(st.session_state.เดลิเวอรี่))
    if st.button("ล้างคิวทั้งหมด (ฉุกเฉิน)"):
        st.session_state.หน้าร้าน = []
        st.session_state.เดลิเวอรี่ = []
        st.success("ล้างคิวแล้ว")
        st.rerun()

ตั้งค่าเริ่มต้น()
หน้าที่เลือก = st.navigation([
    st.Page(หน้าแรก,       title="หน้าแรก",      icon="🏠", default=True),
    st.Page(หน้าลูกค้า,     title="ลูกค้า",        icon="🍜"),
    st.Page(หน้าพนักงาน,    title="พนักงาน",     icon="👨‍🍳"),
    st.Page(หน้าจอร้าน,     title="หน้าจอร้าน",   icon="📺"),
    st.Page(หน้า_Admin,     title="Admin",        icon="🔐"),
])

หน้าที่เลือก.run()
