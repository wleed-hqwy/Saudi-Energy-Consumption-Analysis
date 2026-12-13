import pandas as pd
import numpy as np

# تثبيت العشوائية لضمان ثبات النتائج
np.random.seed(42)

num_records = 1000

# المناطق التشغيلية للشركة السعودية للكهرباء والقطاعات
regions = ['Central (Riyadh)', 'Western (Jeddah)', 'Eastern (Dammam)', 'Southern (Abha)']
sectors = ['Residential', 'Commercial', 'Industrial']

# توليد التواريخ خلال عام كامل (2026)
dates = pd.date_range(start='2026-01-01', end='2026-12-31', periods=num_records)

data = {
    'Meter_ID': [f'MTR-{1000 + i}' for i in range(num_records)],
    'Date': dates,
    'Region': np.random.choice(regions, size=num_records, p=[0.35, 0.30, 0.25, 0.10]),
    'Sector': np.random.choice(sectors, size=num_records, p=[0.60, 0.25, 0.15]),
}

df = pd.DataFrame(data)
df['Month'] = df['Date'].dt.month

# محاكاة استهلاك الكيلوواط/ساعة (kWh) بحيث يرتفع في الصيف (أشهر 6 إلى 9) وفي القطاع الصناعي
base_consumption = np.where(df['Sector'] == 'Industrial', np.random.normal(4500, 800, num_records),
                   np.where(df['Sector'] == 'Commercial', np.random.normal(2200, 400, num_records),
                            np.random.normal(1100, 250, num_records)))

# معامل الصيف في السعودية (زيادة الاستهلاك بسبب التكييف)
summer_multiplier = np.where(df['Month'].isin([6, 7, 8, 9]), 1.45, 1.0)
df['Consumption_kWh'] = np.round(base_consumption * summer_multiplier, 2)

# حساب تكلفة الفاتورة بالريال السعودي (تقديري حسب الشريحة)
rate = np.where(df['Sector'] == 'Residential', 0.18,
       np.where(df['Sector'] == 'Commercial', 0.24, 0.20))
df['Billing_SAR'] = np.round(df['Consumption_kWh'] * rate, 2)

# مدة الانقطاع بالدقائق (Outage Minutes)
df['Outage_Minutes'] = np.random.choice([0, 0, 0, 15, 30, 60, 120], size=num_records, p=[0.70, 0.10, 0.05, 0.06, 0.04, 0.03, 0.02])

# زرع بيانات ناقصة وقيم شاذة لمحاكاة البيانات الواقعية
df.loc[np.random.choice(df.index, 40, replace=False), 'Consumption_kWh'] = np.nan
df.loc[np.random.choice(df.index, 25, replace=False), 'Billing_SAR'] = np.nan
df.loc[np.random.choice(df.index, 5, replace=False), 'Consumption_kWh'] = 99999.0  # قراءات عداد خاطئة (Outliers)

df.drop(columns=['Month'], inplace=True)
df.to_csv('raw_energy_data.csv', index=False)
print("تم توليد بيانات الطاقة الخام بنجاح: raw_energy_data.csv")