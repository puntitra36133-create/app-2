import streamlit as st

# 1. ตั้งค่าหน้าจอ
st.set_page_config(page_title="Magic Finance ✨", layout="centered", page_icon="🌈")

# 2. CSS สำหรับความน่ารัก
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Mali:wght@400;700&display=swap');
    html, body, [class*="css"], .stButton button { font-family: 'Mali', cursive; }
    .stApp { background-color: #FFF5F7; }
    div.stButton > button { border-radius: 15px; border: none; font-size: 1.1rem; padding: 10px 20px; width: 100%; }
    .back-btn > div > button { background-color: #C1E1C1 !important; color: #2E7D32 !important; }
    .dep-btn > div > button { background-color: #FFC1CC !important; color: #D81B60 !important; }
    .loan-btn > div > button { background-color: #AEC6CF !important; color: #01579B !important; }
    h1, h2 { text-align: center; }
    .main-title { color: #FF69B4; font-size: 3rem; margin-bottom: 0; }
    .sub-title { color: #888; margin-bottom: 30px; }
    </style>
""", unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = 'home'

def go_to_page(page_name):
    st.session_state.page = page_name

# --- หน้าแรก (Home) ---
# --- หน้าแรก (Home) ---
if st.session_state.page == 'home':
    st.markdown("<h1 class='main-title'>วางแผนการเงิน ✨</h1>", unsafe_allow_html=True)
    st.markdown("<p class='sub-title'>ยินดีต้อนรับค่ะ เลือกเมนูที่ต้องการคำนวณได้เลย</p>", unsafe_allow_html=True)
    
    st.write(" ")
    # สร้าง 3 คอลัมน์ โดยให้คอลัมน์ซ้ายและขวาเป็นที่ว่าง (Empty space) 
    # เพื่อบีบให้ปุ่มในคอลัมน์กลางอยู่ตรงกึ่งกลางหน้าจอ
    col_left, col_content, col_right = st.columns([1, 2, 1])
    
    with col_content:
        sub_col1, sub_col2 = st.columns(2)
        
        with sub_col1:
            st.markdown("<div style='text-align:center; font-size:60px;'>🐶</div>", unsafe_allow_html=True)
            if st.button("คำนวณเงินฝาก", key="home_dep", use_container_width=True):
                go_to_page('deposit')
                st.rerun()

        with sub_col2:
            st.markdown("<div style='text-align:center; font-size:60px;'>🐱</div>", unsafe_allow_html=True)
            if st.button("คำนวณเงินกู้", key="home_loan", use_container_width=True):
                go_to_page('loan')
                st.rerun()

# --- หน้าเงินฝาก (Deposit Page) ---
elif st.session_state.page == 'deposit':
    st.markdown('<div class="back-btn">', unsafe_allow_html=True)
    if st.button("⬅️ กลับหน้าหลัก"):
        go_to_page('home')
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='color: #FF69B4;'>✨ วางแผนฝากเงิน ✨</h2>", unsafe_allow_html=True)
    
    with st.container():
        p = st.number_input("🐶 1. เงินต้นก้อนแรก (บาท)", value=0.0, step=1000.0)
        pmt = st.number_input("🐶 2. ฝากเพิ่มทุกเดือน (บาท)", value=0.0, step=500.0)
        years = st.number_input("🐶 3. ระยะเวลาที่ฝาก (ปี)", value=0, step=1)
        rate = st.number_input("🐶 4. ดอกเบี้ย (% ต่อปี)", value=0.0, step=0.1)

        st.markdown('<div class="dep-btn">', unsafe_allow_html=True)
        if st.button("เริ่มการคำนวณ ♥️"):
            if years == 0:
                st.error("ใส่จำนวนปีด้วยน้า เดี๋ยวคำนวณไม่ได้ค่ะ 🗓️")
            else:
                r = (rate / 100) / 12
                n = years * 12
                fv = p * ((1 + r)**n) + pmt * (((1 + r)**n - 1) / r) if r > 0 else p + (pmt * n)
                st.balloons()
                st.success(f"🎉 เมื่อครบ {years} ปี คุณจะมีเงินรวม: **{fv:,.2f}** บาท!")
        st.markdown('</div>', unsafe_allow_html=True)

# --- หน้าเงินกู้ (Loan Page) ---
elif st.session_state.page == 'loan':
    st.markdown('<div class="back-btn">', unsafe_allow_html=True)
    if st.button("⬅️ กลับหน้าหลัก"):
        go_to_page('home')
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<h2 style='color: #4682B4;'>✨ วางแผนฝากกู้ ✨</h2>", unsafe_allow_html=True)

    with st.container():
        p_loan = st.number_input("🐱 1. ยอดเงินที่ต้องการกู้ (บาท)", value=0.0, step=10000.0)
        years_loan = st.number_input("🐱 2. ระยะเวลาที่ผ่อน (ปี)", value=0, step=1)
        rate_loan = st.number_input("🐱 3. ดอกเบี้ยธนาคาร (% ต่อปี)", value=0.0, step=0.1)

        st.markdown('<div class="loan-btn">', unsafe_allow_html=True)
        if st.button("เริ่มการคำนวณ ♥️"):
            if years_loan == 0:
                st.error("ต้องใส่จำนวนปีที่จะผ่อนด้วยนะคะ 🗓️")
            else:
                r = (rate_loan / 100) / 12
                n = years_loan * 12
                pmt_val = p_loan * (r * (1 + r)**n) / ((1 + r)**n - 1) if r > 0 else (p_loan / n if n > 0 else 0)
                st.warning(f"🏦 คุณต้องผ่อนชำระเดือนละ: **{pmt_val:,.2f}** บาทค่ะ")
        st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align: center; color: #C1E1C1;'>ออมเงินวันนี้ เพื่อเป็นตัวแม่ในวันหน้า สั่งกาแฟไม่ต้องดูราคา เพราะเรามันเทสดีและมีตังค์ ✨</p>", unsafe_allow_html=True)