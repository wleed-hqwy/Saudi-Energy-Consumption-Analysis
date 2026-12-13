import pandas as pd
import numpy as np

# قراءة البيانات الخام
df = pd.read_csv('raw_energy_data.csv')

print("عدد القيم المفقودة قبل التنظيف:")
print(df.isnull().sum())

# 1. معالجة القراءات الشاذة (Outliers) التي تتجاوز 15,000 كيلوواط/ساعة
outliers_count = (df['Consumption_kWh'] > 15000).sum()
print(f"\nتم رصد {outliers_count} قراءات شاذة (عطل عداد) وسيتم تصحيحها.")
df.loc[df['Consumption_kWh'] > 15000, 'Consumption_kWh'] = np.nan

# 2. تعويض الاستهلاك المفقود بوسيط استهلاك نفس القطاع (Sector)
df['Consumption_kWh'] = df['Consumption_kWh'].fillna(
    df.groupby('Sector')['Consumption_kWh'].transform('median')
)
df['Consumption_kWh'] = df['Consumption_kWh'].round(2)

# 3. تعويض الفواتير المفقودة أو المرتبطة بالقراءات الشاذة بدقة حسب تعرفة القطاع
rates = {'Residential': 0.18, 'Commercial': 0.24, 'Industrial': 0.20}
df['Rate'] = df['Sector'].map(rates)
df['Billing_SAR'] = (df['Consumption_kWh'] * df['Rate']).round(2)
df.drop(columns=['Rate'], inplace=True)

# 4. استخراج أعمدة زمنية إضافية لتسهيل التحليل في Power BI
df['Date'] = pd.to_datetime(df['Date'])
df['Month_Num'] = df['Date'].dt.month
df['Month_Name'] = df['Date'].dt.strftime('%b')
df['Season'] = np.where(df['Month_Num'].isin([6, 7, 8, 9]), 'Peak Summer', 'Normal Season')

print("\nعدد القيم المفقودة بعد التنظيف:")
print(df.isnull().sum())

# حفظ الملف النظيف
df.to_csv('clean_energy_data.csv', index=False)
print("\nتم حفظ البيانات النظيفة بنجاح: clean_energy_data.csv")