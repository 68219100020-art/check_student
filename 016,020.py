import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="ระบบเช็คชื่อออนไลน์",
    page_icon="📝"
)

#กำหนด=วิชา
subject = {
    "science",
    "computer",
    "art"
}

#แสดงหัวข้อเว็บไซต์
st.title("📝ระบบเช็คชื่อออนไลน์")
st.write("ระบบเช็คชื่อออนไลน์")

st.divider()

#แสดงวิชา
st.subheader("ชื่อวิชา")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("science")


with col2:
  st.info("computer")


with col3:
  st.info("art")


st.divider()

#แบบฟอร์มวิชา
st.subheader("แบบฟอร์มเช็คชื่อ")
name = st.text_input("ชื่อผู้เรียน")
subject = st.selectbox(
    "เลือกวิชา",
    ["science","computer","art"]
)
time = st.text_input(
    "กรอกจำนวนชั่วโมงที่เรียน",
    placeholder="กรอกตัวเลข"
)


#การยืนยันการเข้าเรียน
if st.button("ยืนยันการเข้าเรียน"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้เรียน")
  else:
    total = int(time)
      
    st.success("เช็คชื่อเรียบร้อยแล้ว!")

    st.subheader("เวลาเข้าเรียน")

    st.write("ชื่อผู้เรียน:",name)
    st.write("ประเภทวิชา:",subject)
    st.write("จำนวน:",time,"ชั่วโมง")


    st.success(f"ยอดชั่วโมง{total}ชั่วโมง")
st.caption("ระบบเช็คชื่อออนไลน์")
