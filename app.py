import streamlit as st
from core.diagnostics import analyze_id
from core.sequence import analyze_sequence
from core.pmic import analyze_rails
st.set_page_config(page_title="HZ Reverse Lab",layout="wide")
st.title("HZ Reverse Engineering Lab")
st.caption("V0.3 | مختبر هندسي تجريبي")
mode=st.radio("المختبر",["BAT_ID","تغذيات الإقلاع","PMIC"],horizontal=True)
if mode=="BAT_ID":
    st.caption("نموذج مقسم جهد مثالي؛ لا يمثل جميع دوائر PMIC")
    v=st.number_input("جهد التغذية V",min_value=0.001,value=1.8)
    r=st.number_input("مقاومة الرفع kΩ",min_value=0.001,value=100.0)
    i=st.number_input("مقاومة البطارية kΩ",min_value=0.0,value=10.0)
    m=st.number_input("الفولت المقاس V",min_value=0.0,value=0.164,format="%.4f")
    t=st.number_input("هامش الخطأ V",min_value=0.001,value=0.05)
    a=analyze_id(v,r,i,m,t)
    st.metric("الجهد المتوقع",f"{a['expected']:.4f} V",f"{a['delta']:+.4f} V فرق القياس")
    st.write("المقاومة المكافئة المستنتجة kΩ",a["inferred_kohm"])
    st.info({"within_tolerance":"ضمن الهامش المحدد","investigate_low":"افحص التسريب ومقاومة الرفع والتغذية","investigate_high":"افحص انقطاع مسار ID أو تغير المقاومات"}[a["status"]])
elif mode=="تغذيات الإقلاع":
    st.warning("قيم مرجعية تجريبية قابلة للتعديل، وليست مواصفات جهاز محدد. القياس اليدوي لا يثبت التوقيت.")
    rows=st.data_editor([{"rail":"VIO18","low":1.7,"high":1.9,"measured":None},{"rail":"VCORE","low":0.6,"high":1.1,"measured":None}],num_rows="dynamic",column_config={"measured":st.column_config.NumberColumn("Measured V")})
    if st.button("تحليل القياسات"):
        if any(not x["rail"] or x["low"] is None or x["high"] is None or x["low"]>x["high"] for x in rows):
            st.error("تحقق من الحدود والأسماء")
        else:
            st.dataframe(analyze_sequence([(x["rail"],x["low"],x["high"]) for x in rows],{x["rail"]:x["measured"] for x in rows}))

else:
    st.header("مختبر PMIC")
    st.warning("نموذج افتراضي للتدريب فقط. عدل الحدود والعلاقات حسب مخطط الجهاز؛ لا يمثل تسلسل شريحة محددة.")
    rows=st.data_editor([
        {"rail":"VBAT","low":3.5,"high":4.4,"requires":"","measured":None},
        {"rail":"VIO18","low":1.7,"high":1.9,"requires":"VBAT","measured":None},
        {"rail":"VCORE","low":0.6,"high":1.1,"requires":"VBAT","measured":None}
    ],num_rows="dynamic",column_config={"measured":st.column_config.NumberColumn("Measured V")})
    if st.button("تحليل PMIC"):
        names=[x["rail"] for x in rows]
        if any(not x["rail"] or x["low"] is None or x["high"] is None or x["low"]>x["high"] for x in rows) or len(set(names))!=len(names):
            st.error("تحقق من الأسماء والحدود وعدم تكرار المسارات")
        else:
            ref={x["rail"]:{"low":x["low"],"high":x["high"],"requires":[d.strip() for d in (x["requires"] or "").split(",") if d.strip()]} for x in rows}
            st.dataframe(analyze_rails(ref,{x["rail"]:x["measured"] for x in rows}))
