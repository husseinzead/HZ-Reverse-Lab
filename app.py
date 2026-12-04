import streamlit as st
from core.diagnostics import analyze_id
from core.sequence import analyze_sequence
from core.pmic import analyze_rails
from core.electronics import ntc_resistance, ntc_temperature, divider, load_model, charging_path, parallel_resistance
st.set_page_config(page_title="HZ Reverse Lab",layout="wide")
st.title("HZ Reverse Engineering Lab")
st.caption("V1.0 | مختبر هندسي تجريبي")
mode=st.sidebar.radio("المختبر",["BAT_ID","تغذيات الإقلاع","PMIC","NTC","مسار الشحن","حقن الجهد","مقاومات التوازي","سجل التجارب","الشبكة والشاشة","البروتوكولات","الهندسة العكسية","تحليل مصدر التغذية","مقارنة البوردات","مرجع المسارات"])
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

elif mode=="PMIC":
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

elif mode=="NTC":
    st.header("مختبر حرارة البطارية")
    st.caption("نموذج Beta لثرمستور NTC مع مقاومة رفع؛ القيم الافتراضية ليست مواصفات هاتف.")
    r25=st.number_input("R25 Ω",min_value=1.0,value=10000.0)
    beta=st.number_input("Beta K",min_value=1.0,value=3950.0)
    pull=st.number_input("Pull-up Ω",min_value=1.0,value=10000.0)
    v=st.number_input("Vref V",min_value=0.001,value=1.8)
    temp=st.slider("درجة الحرارة °C",-20,100,25)
    resistance=ntc_resistance(temp,r25,beta)
    st.metric("NTC Ω",f"{resistance:.1f}")
    st.metric("TH voltage",f"{divider(v,pull,resistance):.4f} V")
    st.line_chart({"TH voltage":[divider(v,pull,ntc_resistance(t,r25,beta)) for t in range(-20,101)]},x_label="درجة الحرارة +20 (°C)")
    measured=st.number_input("المقاومة المقاسة Ω",min_value=1.0,value=10000.0)
    try:
        st.metric("الحرارة المستنتجة",f"{ntc_temperature(measured,r25,beta):.2f} °C")
    except ValueError as e:
        st.error(str(e))
elif mode=="مسار الشحن":
    st.header("تحليل هبوط الجهد في مسار الشحن")
    st.caption("قِس طرفي المسار في نفس اللحظة وتحت الحمل نفسه؛ لا تستخدم النموذج عبر محول DC-DC.")
    vin=st.number_input("جهد بداية المسار V",min_value=0.0,value=5.0)
    vout=st.number_input("جهد نهاية المسار V",min_value=0.0,value=4.8)
    current=st.number_input("تيار المسار A",min_value=0.001,value=1.0)
    if vout>vin:
        st.warning("تحقق من اتجاه التيار ونقاط القياس")
    else:
        resistance,power=charging_path(vin,vout,current)
        st.metric("المقاومة المكافئة Ω",f"{resistance:.4f}")
        st.metric("الفقد W",f"{power:.4f}")
elif mode=="حقن الجهد":
    st.header("محاكاة حمل مقاومي")
    st.warning("محاكاة حسابية فقط وليست توصية بحقن الجهد. تحقق من الحد الأقصى للمسار واعزل مصادر التغذية قبل أي تجربة.")
    v=st.number_input("جهد افتراضي V",min_value=0.0,value=0.5)
    r=st.number_input("مقاومة الحمل Ω",min_value=0.001,value=10.0)
    i,p=load_model(v,r)
    st.metric("التيار A",f"{i:.4f}")
    st.metric("القدرة W",f"{p:.4f}")
elif mode=="مقاومات التوازي":
    st.header("حساب المقاومة المكافئة")
    raw=st.text_input("المقاومات بالأوم مفصولة بفاصلة","100,100")
    try:
        st.metric("المقاومة المكافئة Ω",f"{parallel_resistance([float(x) for x in raw.split(',')]):.4f}")
    except (ValueError,ZeroDivisionError):
        st.error("أدخل مقاومات موجبة")
elif mode=="سجل التجارب":
    import csv,io
    st.header("سجل التجارب")
    st.caption("البيانات مؤقتة خلال الجلسة؛ نزّل CSV لحفظها محلياً.")
    if "experiments" not in st.session_state:
        st.session_state.experiments=[]
    with st.form("experiment"):
        device=st.text_input("الجهاز")
        rail=st.text_input("المسار")
        phase=st.selectbox("حالة القياس",["بدون تغذية","قبل التشغيل","أثناء الإقلاع","بعد التشغيل"])
        reading=st.text_input("القراءة والوحدة")
        notes=st.text_area("الملاحظات")
        if st.form_submit_button("إضافة"):
            if device.strip() and rail.strip() and reading.strip():
                st.session_state.experiments.append(dict(device=device,rail=rail,phase=phase,reading=reading,notes=notes))
            else:
                st.error("أدخل الجهاز والمسار والقراءة")
    st.dataframe(st.session_state.experiments)
    buf=io.StringIO()
    writer=csv.DictWriter(buf,fieldnames=["device","rail","phase","reading","notes"])
    writer.writeheader()
    writer.writerows(st.session_state.experiments)
    st.download_button("تنزيل سجل CSV",buf.getvalue().encode("utf-8-sig"),"experiments.csv","text/csv")

elif mode=="الشبكة والشاشة":
    from core.faults import CASES,next_checks
    st.header("مختبر تشخيص الشبكة والشاشة")
    st.caption("فرضيات فحص وليست تشخيصاً قطعياً. استخدم مخطط الجهاز ومقارنات بورد سليم.")
    case=st.selectbox("العطل",list(CASES))
    observations={}
    for key,question,hint in CASES[case]:
        observations[key]=st.radio(question,["unknown","yes","no"],format_func=lambda x:{"unknown":"لم يفحص","yes":"نعم","no":"لا"}[x],key=case+key,horizontal=True)
    for row in next_checks(case,observations):
        st.markdown("**"+row["question"]+"**")
        st.info(row["check"])
    if not next_checks(case,observations):
        st.info("اكتملت الفحوص المدرجة؛ لا يعني ذلك سلامة الجهاز. تابع الفحص حسب المخطط.")

elif mode=="البروتوكولات":
    from core.reverse import uart_timing,i2c_address
    st.header("مختبر البروتوكولات")
    protocol=st.radio("Protocol",["UART","I2C"])
    if protocol=="UART":
        baud=st.number_input("Baud",min_value=1,value=921600)
        bits=st.selectbox("Data bits",[5,6,7,8,9],index=3)
        parity=st.checkbox("Parity")
        stop=st.selectbox("Stop bits",[1,1.5,2])
        bit,frame,rate=uart_timing(baud,bits,parity,stop)
        st.metric("Bit duration µs",f"{bit:.4f}")
        st.metric("Frame duration µs",f"{frame:.4f}")
        st.metric("Frames/s",f"{rate:.1f}")
    else:
        addr=st.number_input("7-bit address (decimal)",min_value=0,max_value=127,value=80)
        st.write("Write:",hex(i2c_address(addr)))
        st.write("Read:",hex(i2c_address(addr,True)))
        st.caption("بعض العناوين محجوزة؛ الحساب لا يثبت وجود جهاز على الناقل.")
    st.warning("هذه أدوات حسابية وليست ملتقط إشارات أو محلل بروتوكول فعلي.")
elif mode=="الهندسة العكسية":
    from core.reverse import fit_divider
    st.header("مختبر الهندسة العكسية")
    st.caption("استنتاج مقاومة رفع مجهولة بافتراض نموذج مقسم جهد. استخدم قياسات مستقلة وآمنة؛ البيانات الافتراضية محاكاة.")
    rows=st.data_editor([{"Vref":1.8,"R_ohm":10000,"Vout":0.163636},{"Vref":1.8,"R_ohm":22000,"Vout":0.32459},{"Vref":1.8,"R_ohm":47000,"Vout":0.57551}],num_rows="dynamic")
    if st.button("استنتاج النموذج"):
        try:
            rp,rmse,errors=fit_divider([(float(x["Vref"]),float(x["R_ohm"]),float(x["Vout"])) for x in rows])
            st.metric("Pull-up inferred Ω",f"{rp:.2f}")
            st.metric("RMSE V",f"{rmse:.6f}")
            st.line_chart(errors)
            st.info("اختبر النموذج بقياسات جديدة لم تستخدم في الاستنتاج. التطابق لا يثبت التصميم الداخلي.")
        except (ValueError,TypeError,KeyError) as e:
            st.error(str(e))

elif mode=="تحليل مصدر التغذية":
    from core.advanced import fit_source
    st.header("استنتاج نموذج مصدر التغذية")
    st.caption("نموذج ثيفينن الخطي ضمن نطاق القياسات فقط. القيم الافتراضية محاكاة.")
    rows=st.data_editor([{"I_A":0.0,"V":4.0},{"I_A":1.0,"V":3.9},{"I_A":2.0,"V":3.8}],num_rows="dynamic")
    try:
        voc,rs,rmse=fit_source([(float(x["I_A"]),float(x["V"])) for x in rows])
        st.metric("Voc V",f"{voc:.4f}")
        st.metric("Rs Ω",f"{rs:.4f}")
        st.metric("RMSE V",f"{rmse:.6f}")
        if rs<0: st.warning("المقاومة المستنتجة سالبة؛ تحقق من النموذج والقياسات.")
        st.scatter_chart(rows,x="I_A",y="V")
    except (ValueError,TypeError,KeyError) as e:
        st.error(str(e))
elif mode=="مقارنة البوردات":
    import csv,io
    from core.advanced import compare_boards
    st.header("مقارنة البورد السليم بالعاطل")
    st.caption("استخدم نفس الموديل وحالة التشغيل ونقطة القياس. الجهد بالفولت.")
    template="rail,phase,reference,measured,tolerance\nVIO18,boot,1.8,0,0.1\n"
    st.download_button("تنزيل قالب CSV",template,"comparison.csv","text/csv")
    upload=st.file_uploader("استيراد CSV",type=["csv"])
    try:
        base=list(csv.DictReader(io.StringIO(upload.getvalue().decode("utf-8-sig")))) if upload else list(csv.DictReader(io.StringIO(template)))
        base=[dict(rail=x["rail"],phase=x["phase"],reference=float(x["reference"]),measured=float(x["measured"]),tolerance=float(x["tolerance"])) for x in base]
        rows=st.data_editor(base,num_rows="dynamic")
        result=compare_boards([(x["rail"],x["phase"],float(x["reference"]),float(x["measured"]),float(x["tolerance"])) for x in rows])
        st.dataframe(result)
        buf=io.StringIO()
        writer=csv.DictWriter(buf,fieldnames=["rail","phase","reference","measured","delta","status"])
        writer.writeheader()
        writer.writerows(result)
        st.download_button("تنزيل التقرير",buf.getvalue(),"report.csv","text/csv")
    except (ValueError,TypeError,KeyError) as e:
        st.error(str(e))
else:
    from core.reference import SIGNALS
    st.header("مرجع المسارات")
    query=st.text_input("بحث").casefold()
    st.dataframe([dict(signal=s,function=f,phase=p,notes=n) for s,f,p,n in SIGNALS if query in (s+f+p+n).casefold()])
    st.caption("مرجع عام؛ المواصفات الدقيقة تؤخذ من مخطط الجهاز.")
