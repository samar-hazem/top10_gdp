import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1) جلب الصفحة
url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# 2) أول جدول wikitable
table = soup.find("table", {"class": "wikitable"})
rows = table.find_all("tr")

# 3) تحويله إلى DataFrame
data = []
for row in rows:
    cols = row.find_all(["td", "th"])
    cols = [col.get_text(strip=True) for col in cols]
    data.append(cols)

df = pd.DataFrame(data)

# 4) اختيار العمودين المهمين
df = df[[0, 1]]
df.columns = ["Country", "GDP_IMF"]

# 5) إزالة الصفوف الأولى (العناوين)
df = df.drop([0, 1])

# 6) تنظيف القيم (إزالة الفواصل + الحروف الغريبة)
df["GDP_IMF"] = (
    df["GDP_IMF"]
    .str.replace(",", "", regex=False)         # إزالة الفواصل
    .str.replace("—", "", regex=False)         # إزالة الشرطة الطويلة
    .str.replace(r"\[.*?\]", "", regex=True)   # إزالة الملاحظات مثل [n 1]
)

# 7) تحويل إلى أرقام (القيم الغير قابلة للتحويل = NaN)
df["GDP_IMF"] = pd.to_numeric(df["GDP_IMF"], errors="coerce")

# 8) تحويل لمليار دولار
df["GDP_Billion"] = (df["GDP_IMF"] / 1000).round(2)

# 9) ترتيب وأخذ أكبر 10
top10 = df.dropna().sort_values(by="GDP_Billion", ascending=False).head(10)

print(" أكبر 10 اقتصادات في العالم (IMF 2025):\n")
print(top10)

# 11) حفظ النتيجة في ملف CSV
top10.to_csv("top10_gdp.csv", index=False, encoding="utf-8-sig")
print("\n تم حفظ الملف باسم top10_gdp.csv")