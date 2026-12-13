# Saudi Smart Grid & Energy Consumption Analysis

An end-to-end data analysis project simulating, cleaning, and visualizing smart meter electricity consumption, billing revenue, and grid reliability across major Saudi operational regions (Central, Western, Eastern, and Southern).

![Dashboard Preview](Screenshot%202026-12-13%20055809.png)

## Tech Stack & Tools
* **Python (Pandas, NumPy):** Synthetic smart meter data generation incorporating Saudi seasonal summer peaks, outlier detection (>15,000 kWh meter faults), and sector-based median imputation.
* **Power BI:** Interactive dark-mode executive dashboard featuring KPI cards, time-series load curves, sectoral distribution charts, and regional slicers.
* **VS Code & GitHub:** Modular ETL pipeline and version control.

## Project Structure
* **1_generate_energy_data.py:** Simulates 1,000 smart meter records with realistic seasonal variance, missing values, and faulty readings.
* **2_clean_energy_data.py:** Detects and corrects meter outliers, performs group-based median imputation by sector, recalculates tariff billing, and extracts time-series features.
* **raw_energy_data.csv:** Raw dataset prior to preprocessing.
* **clean_energy_data.csv:** Cleaned dataset ready for BI reporting.
* **Energy_Dashboard.pbix:** Power BI interactive dashboard file.
* **dashboard_preview.png:** High-resolution dashboard snapshot.
* **README.md:** Project documentation.

## Key Business Insights
* **Overall Scale & Revenue:** Tracked 1,000 smart meters consuming a total of **2.20M kWh** and generating **452.76K SAR** in billing revenue.
* **Seasonal Peak Load:** Consumption surges sharply during the peak summer months (June through September), driven by high cooling demand across all regions.
* **Sectoral Breakdown:** The Industrial sector accounts for the largest share of energy consumption (**35.66%** / ~782.8K kWh), followed by Commercial (**32.51%** / ~713.8K kWh) and Residential (**31.83%** / ~698.7K kWh).
* **Regional Performance:** Central (Riyadh) and Western (Jeddah) regions lead total electricity demand, while Southern (Abha) records the lowest overall load.
* **Grid Reliability:** Average outage duration across the network stands at **6.38 minutes** per recorded event.

## How to Run
1. Run `python 1_generate_energy_data.py` to generate the raw smart meter dataset.
2. Run `python 2_clean_energy_data.py` to clean outliers, impute missing values, and export the processed dataset.
3. Open `Energy_Dashboard.pbix` in Power BI Desktop to explore the interactive visuals.

## ملخص المشروع وما تم إنجازه

يمثل هذا المشروع دراسة تحليلية متكاملة لأداء الشبكة الكهربائية واستهلاك الطاقة في المملكة العربية السعودية عبر أربع مناطق تشغيلية رئيسية (الوسطى، الغربية، الشرقية، والجنوبية)، مصمم لمحاكاة بيئة العمل وتحليل البيانات في قطاع الطاقة والكهرباء.

**الهدف من المشروع**
الإجابة على أهم الأسئلة التشغيلية في قطاع الطاقة: متى تحدث أحمال الذروة السنوية؟ أي القطاعات (السكني، التجاري، الصناعي) يستهلك الحصة الأكبر من الطاقة؟ وكيف يتوزع الاستهلاك ومؤشر الانقطاعات بين مناطق المملكة؟

**خطوات العمل التي نفذتها**
1. **محاكاة بيانات العدادات الذكية:** بناء قاعدة بيانات تضم 1,000 سجل لقراءات العدادات الذكية على مدار العام، مع مراعاة ارتفاع الأحمال في فصل الصيف وتفاوت التعرفة الكهربائية حسب القطاع، إضافة إلى زرع قراءات خاطئة وبيانات ناقصة لمحاكاة أعطال العدادات الواقعية.
2. **المعالجة والتنظيف المتقدم:** تطوير خوارزمية تنظيف تقوم باكتشاف القراءات الشاذة (Outliers) وتصحيحها، وتعويض القيم المفقودة باستخدام الوسيط الإحصائي الخاص بكل قطاع على حدة لضمان أعلى دقة دون التأثير على طبيعة البيانات.
3. **لوحة التحكم التنفيذية (Power BI):** تصميم لوحة تحكم تفاعلية تتيح لمتخذ القرار مراقبة إجمالي الاستهلاك والإيرادات ومتوسط مدة الانقطاعات، مع إمكانية تصفية البيانات لحظياً حسب المنطقة أو القطاع.

**أبرز الاستنتاجات**
* بلغ إجمالي الاستهلاك المسجل **2.20 مليون كيلوواط/ساعة** بإيرادات إجمالية قدرها **452.76 ألف ريال سعودي** عبر 1,000 عداد ذكي.
* يوضح المنحنى الزمني قفزة واضحة في الأحمال الكهربائية خلال أشهر الذروة الصيفية (من يونيو إلى سبتمبر) نتيجة ارتفاع أحمال التكييف.
* يتصدر القطاع الصناعي حصة الاستهلاك بنسبة **35.66%**، يليه القطاع التجاري بنسبة **32.51%**، ثم القطاع السكني بنسبة **31.83%**.
* تتركز أعلى أحمال الاستهلاك جغرافياً في المنطقة الوسطى (الرياض) والمنطقة الغربية (جدة)، بينما يحافظ متوسط الانقطاعات على مستوى منخفض يبلغ **6.38 دقائق**.
