import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np
from scipy import stats
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')
salaryDataAIGC = df['salaryDesc']
salaryDataIT = dt['salarydesc']

def sameUnit(salaryDesc):
    salaryDesc = salaryDesc.lower()
    if 'k' in salaryDesc:
        salary_range = re.findall(r'\d+', salaryDesc)
        average_salary = (int(salary_range[0]) + int(salary_range[1])) / 2 * 1000
        if '薪' in salaryDesc:
            salaries_per_year = int(re.findall(r'(\d+)薪', salaryDesc)[0])
            return average_salary * salaries_per_year
        else:
            return average_salary * 12
    elif '元/天' in salaryDesc:
        daily_salary = re.findall(r'\d+', salaryDesc)
        return ((int(daily_salary[0]) + int(daily_salary[1])) / 2) * 365
    elif '元/月' in salaryDesc:
        month_salary = re.findall(r'\d+', salaryDesc)
        return ((int(month_salary[0]) + int(month_salary[1])) / 2) * 12
    elif '元/时' in salaryDesc:
        hour_salary = re.findall(r'\d+', salaryDesc)
        return ((int(hour_salary[0]) + int(hour_salary[1])) / 2) * 365 * 8
    else:
        return 0

#pd.set_option('display.max_rows', 1000)
#print(salaryDataAfterUnit)
salaryDataAfterUnitAI = salaryDataAIGC.apply(sameUnit)
df['salaryDataAfterUnit'] = salaryDataAfterUnitAI
df['salaryDataAfterUnit'] = pd.to_numeric(df['salaryDataAfterUnit'], errors='coerce')
bins = [-1,300000,600000,900000,1200000,float('inf')]
df['range'] = pd.cut(df['salaryDataAfterUnit'], bins=bins, labels=['0-30w', '30-60w', '60-90w','90-120w', '120w以上'])
dataAI = df['range'].value_counts().sort_index()
AIper = (dataAI/dataAI.sum())*100
plt.figure(figsize=(7,6))
ax = AIper.plot(kind='bar')
plt.xlabel('年薪区间(万)')
plt.ylabel('百分比 (%)')
#plt.title('AIGC行业年薪等级（百分比）')
plt.xticks(rotation=0.2)
for i in ax.patches:
    ax.text(i.get_x() + i.get_width() / 2, i.get_height() + 0.5, f'{i.get_height():.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图7. AIGC行业年薪等级（百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图7. AIGC行业年薪等级（百分比）.png',dpi=300)
plt.show()


salaryDataAfterUnitIT = salaryDataIT.apply(sameUnit)
salaryDataAfterUnitIT.to_excel('salaryDataAfterUnitit.xlsx', index=False)
dt['salaryDataAfterUnit'] = salaryDataAfterUnitIT
dt['salaryDataAfterUnit'] = pd.to_numeric(dt['salaryDataAfterUnit'], errors='coerce')
bins = [-1,300000,600000,900000,1200000,float('inf')]
dt['range'] = pd.cut(dt['salaryDataAfterUnit'], bins=bins, labels=['0-30w', '30-60w', '60-90w','90-120w', '120w以上'])
dataIT = dt['range'].value_counts().sort_index()
ITper = (dataIT/dataIT.sum())*100
'''
ax2=ITper.plot(kind='bar')
plt.xlabel('年薪区间(万)')
plt.ylabel('百分比 (%)')
plt.title('IT行业年薪等级（百分比）')
plt.xticks(rotation=0)
for i in ax2.patches:
    ax2.text(i.get_x() + i.get_width() / 2, i.get_height() + 0.5, f'{i.get_height():.2f}%', ha='center', va='bottom')
plt.show()
'''




difference = AIper - ITper
colors = ['green' if x < 0 else 'red' for x in difference]
ax3=difference.plot(kind = 'bar',color=colors)
plt.xlabel('年薪区间(万)')
plt.ylabel('百分比 (%)差值')
#plt.title('AIGC与IT行业年薪等级差异对比（百分比）')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.5
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.2)
plt.figtext(0.5, 0.01, '图8. AIGC与IT行业年薪等级差异对比（百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图8. AIGC与IT行业年薪等级差异对比（百分比）.png',dpi=300)
plt.show()






bins = [-1, 600000, float('inf')]
labels = ['60w以下', '60w以上']

df['salaryCategory'] = pd.cut(df['salaryDataAfterUnit'], bins=bins, labels=labels)
dataAIBelow60w = df[df['salaryCategory'] == '60w以下']['salaryDataAfterUnit']
dataAIAbove60w = df[df['salaryCategory'] == '60w以上']['salaryDataAfterUnit']

dt['salaryCategory'] = pd.cut(dt['salaryDataAfterUnit'], bins=bins, labels=labels)
dataITBelow60w = dt[dt['salaryCategory'] == '60w以下']['salaryDataAfterUnit']
dataITAbove60w = dt[dt['salaryCategory'] == '60w以上']['salaryDataAfterUnit']

# 假设有两个列表list1和list2，它们是独立样本
list1 = list(dataAIBelow60w)
list2 = list(dataITBelow60w)
t_stat, p_value = stats.ttest_ind(list1, list2)
print(f"t-statistic: {t_stat}, p-value: {p_value}")
if p_value < 0.05:
    print("两个列表之间存在显著差异。")
else:
    print("两个列表之间没有显著差异。")













'''
salaryDataAfterUnit = salaryDataAIGC.apply(sameUnit)
df['salaryDataAfterUnit'] = salaryDataAfterUnit
df.to_excel('findMaxAIGC.xlsx', index=False)

salaryDataAfterUnit = salaryDataIT.apply(sameUnit)
dt['salaryDataAfterUnit'] = salaryDataAfterUnit
dt.to_excel('findMaxIT.xlsx', index=False)
'''





'''
averageAnnualSalary = salaryDataAfterUnit.mean()
print(f'有关大模型行业的平均年薪为:{averageAnnualSalary:.2f}元')
print(salaryDataAfterUnit)
'''


'''
salaryDataAfterUnitAIGC = salaryDataAIGC.apply(sameUnit)
averageAnnualSalaryAIGC = salaryDataAfterUnitAIGC.mean()
print(f'有关AIGC行业的平均年薪为:{averageAnnualSalaryAIGC:.2f}元')
print(salaryDataAfterUnitAIGC)
'''
