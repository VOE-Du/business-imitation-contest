import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

#aigc
areaCountsAIGC = df['areaDistrict'].value_counts()
AIper = (areaCountsAIGC/areaCountsAIGC.sum())*100
# 过滤出百分比大于或等于2%的数据
AIper = AIper[AIper >= 2]
plt.figure(figsize=(8,6))
ax1 = AIper.plot(kind='bar')
#plt.title('AIGC人才在不同市区的需求量柱状图(百分比)')
plt.xlabel('市区名称')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.3
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图15. AIGC与IT人才在不同城市的需求量差异图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图15. AIGC人才在不同市区的需求量柱状图(百分比).png',dpi=300)
plt.show()


#it
areaCountsIT = dt['areadistrict'].value_counts()
ITper = (areaCountsIT/areaCountsIT.sum())*100
#ITper = ITper[ITper >= 2]
ax2=ITper.plot(kind='bar')
plt.title('IT人才在不同市区的需求量柱状图(百分比)')
plt.xlabel('市区名称')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax2.patches:
    height = i.get_height()
    if height > 0:
        label_position = height  # 正值的标签稍微下移以放在柱内
    else:
        label_position = height  # 负值的标签稍微上移以放在柱内
    ax2.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()


ITper = ITper.reindex(AIper.index, fill_value=0)
difference = AIper - ITper
colors = ['green' if x < 0 else 'red' for x in difference]
plt.figure(figsize=(8,6))
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT人才在不同市区的需求量差异图(百分比）')
plt.xlabel('市区名称')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.4
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图16. AIGC与IT人才在不同市区的需求量差异图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图16. AIGC与IT人才在不同市区的需求量差异图(百分比）.png',dpi=300)
plt.show()