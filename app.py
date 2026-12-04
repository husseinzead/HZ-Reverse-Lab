import streamlit as st
from core.battery import battery_id_voltage
st.set_page_config(page_title='HZ Reverse Lab', layout='wide')
st.title('HZ Reverse Engineering Lab')
st.header('مختبر تعريف البطارية BAT_ID')
st.caption('نموذج مثالي لمقسم الجهد، وليس مواصفات شريحة محددة')
v=st.number_input('جهد التغذية V',min_value=0.0,value=1.8)
r=st.number_input('مقاومة الرفع kΩ',min_value=0.001,value=100.0)
i=st.number_input('مقاومة البطارية kΩ',min_value=0.0,value=10.0)
st.metric('BAT_ID المتوقع',f'{battery_id_voltage(v,r,i):.4f} V')
