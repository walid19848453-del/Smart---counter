import streamlit as st
from PIL import Image
import pandas as pd

st.set_page_config(
    page_title="العدّاد الذكي",
    page_icon="🔢",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');
html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Cairo', sans-serif;
}
.block-container {
    max-width: 760px;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}
.hero {
    direction: rtl;
    text-align: center;
    padding: 1.3rem 1rem;
    border-radius: 20px;
    background: linear-gradient(135deg, #e8f5ee, #eef5ff);
    margin-bottom: 1.2rem;
}
.hero h1 { margin: 0; color: #145c3b; font-size: 2rem; }
.hero p { margin: .45rem 0 0; color: #426052; }
.rtl { direction: rtl; text-align: right; }
.note {
    direction: rtl; text-align: right; background: #fff8e6;
    border: 1px solid #f2dfaa; padding: .85rem 1rem;
    border-radius: 12px; color: #654d16;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🔢 العدّاد الذكي</h1>
  <p>ارفع صورة، وسنساعدك على التعرف على الأشياء وعدّ كل نوع</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="rtl"><h3>1. اختر صورة من هاتفك</h3><p>اختر صورة واضحة تحتوي على الأشياء التي تريد عدّها.</p></div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "رفع صورة",
    type=["jpg", "jpeg", "png", "webp"],
    help="الصيغ المدعومة: JPG وPNG وWEBP",
)

if uploaded_file is not None:
    try:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="الصورة المختارة", use_container_width=True)
        st.success(f"تم تحميل الصورة بنجاح — الأبعاد: {image.width} × {image.height} بكسل")
        st.markdown('<div class="rtl"><h3>2. تحليل الصورة</h3></div>', unsafe_allow_html=True)
        st.info("واجهة رفع الصور جاهزة. في المرحلة الثانية سنربطها بمحرك الذكاء الاصطناعي لاكتشاف الأشياء ورسم إطار حول كل قطعة.")
        st.button("تحليل الصورة", disabled=True, help="سيتم تفعيل هذا الزر بعد إضافة محرك الذكاء الاصطناعي في المرحلة الثانية.")
    except Exception:
        st.error("تعذر فتح الصورة. جرّب صورة بصيغة JPG أو PNG.")

else:
    st.markdown("""
    <div class="note">
    <b>نصيحة للحصول على عدّ أدق:</b><br>
    صوّر الأشياء من الأعلى، واجعل الإضاءة جيدة، وحاول ترك مسافة بسيطة بين القطع حتى لا تتداخل.
    </div>
    """, unsafe_allow_html=True)

st.divider()
st.markdown('<div class="rtl"><h3>3. النتائج</h3><p>ستظهر هنا أسماء الأصناف وعدد كل صنف بعد إضافة الذكاء الاصطناعي.</p></div>', unsafe_allow_html=True)

sample = pd.DataFrame({
    "الصنف": ["مثال توضيحي فقط"],
    "العدد": ["—"],
})
st.dataframe(sample, hide_index=True, use_container_width=True)

st.caption("الإصدار الأول — واجهة رفع الصور فقط. لا يصدر هذا الإصدار أعداداً فعلية بعد.")
