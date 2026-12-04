SIGNALS=[
("VBAT","مصدر الطاقة الرئيسي","قبل التشغيل وتحت الحمل","DC voltage; compare battery and PMIC input"),
("VCORE","تغذية النواة","أثناء الإقلاع والتشغيل","DC reading may miss transient rails"),
("VIO18","تغذية واجهات رقمية","حسب حالة التشغيل","1.8 V nominal only if schematic confirms"),
("SIM_VCC","تغذية SIM","عند طلب قراءة البطاقة","Often 1.8 or 3 V; verify design"),
("RFFE","ناقل تحكم RF","أثناء نشاط المودم","DC cannot validate protocol"),
("LCD_RESET","إعادة ضبط الشاشة","عند تفعيل العرض","DC cannot validate pulse timing"),
("VSP/VSN","تغذية انحياز الشاشة","عند طلب العرض","Polarity and magnitude depend on panel"),
("NTC","استشعار الحرارة","حسب تفعيل ADC","Compare resistance unpowered and voltage powered"),
("VBUS","مدخل USB","عند توصيل الشاحن","Negotiated voltage depends on protocol"),
("I2C","ناقل التحكم","أثناء نشاط الطرفيات","Check pull-up and idle level; capture needed for data")
]
