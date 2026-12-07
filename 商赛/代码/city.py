import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
#导入数据
df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

#aigc
areaCountsAIGC = df['cityName'].value_counts()
AIper = (areaCountsAIGC/areaCountsAIGC.sum())*100
#删掉后面的数据
cs_percentage = AIper.get('长沙', 0)
AIper = AIper[AIper >= cs_percentage]
#百分比画图
plt.figure(figsize=(8,6))
ax1 = AIper.plot(kind='bar')
#plt.title('AIGC人才在不同城市的需求量柱状图(百分比)')
plt.xlabel('城市名称')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图13. AIGC人才在不同城市的需求量柱状图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图13. AIGC人才在不同城市的需求量柱状图(百分比).png',dpi=300)
plt.show()


#it
areaCountsIT = dt['cityname'].value_counts()
ITper = (areaCountsIT/areaCountsIT.sum())*100
'''
#删掉后面的数据
cs_percentage = ITper.get('济南', 0)
ITper = ITper[ITper >= cs_percentage]
'''
ax2=ITper.plot(kind='bar')
plt.title('IT人才在不同城市的需求量柱状图(百分比)')
plt.xlabel('城市名称')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax2.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax2.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()


ITper = ITper.reindex(AIper.index, fill_value=0)
difference = AIper - ITper
colors = ['green' if x < 0 else 'red' for x in difference]
plt.figure(figsize=(8,6))
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT人才在不同城市的需求量差异图(百分比）')
plt.xlabel('城市名称')
plt.ylabel('公司数量(百分比)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.8
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图14. AIGC与IT人才在不同城市的需求量差异图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图14. AIGC与IT人才在不同城市的需求量差异图(百分比）.png',dpi=300)
plt.show()