import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

#导入数据
df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')
dt['brandstagename'] = dt['brandstagename'].replace('沪深A股上市', '已上市')
dt['brandstagename'] = dt['brandstagename'].replace('新三板上市', '已上市')
dt['brandstagename'] = dt['brandstagename'].replace('创业板上市', '已上市')
dt['brandstagename'] = dt['brandstagename'].replace('港股上市', '已上市')
dt['brandstagename'] = dt['brandstagename'].replace('其他股票市场上市', '已上市')
dt['brandstagename'] = dt['brandstagename'].replace('科创板上市', '已上市')
dt['brandstagename'] = dt['brandstagename'].replace('美股上市', '已上市')


#AIGC
companyStageCountAI = df.groupby('brandStageName').size().sort_values(ascending=False)
companyStagePercentageAI = (companyStageCountAI / companyStageCountAI.sum()) * 100
ax1 = companyStagePercentageAI.plot(kind='bar')
#plt.title('AIGC行业部分公司阶段柱状图(百分比)')
plt.xlabel('公司阶段')
plt.ylabel('百分比 (%)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图11. AIGC行业部分公司所在阶段柱状图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图11. AIGC行业部分公司所在阶段柱状图(百分比).png',dpi=300)
plt.show()

#IT
companyStageCountIT = dt.groupby('brandstagename').size().sort_values(ascending=False)
companyStagePercentageIT = (companyStageCountIT / companyStageCountIT.sum()) * 100
ax2 = companyStagePercentageIT.plot(kind='bar')
plt.title('IT行业部分公司阶段柱状图')
plt.xlabel('公司阶段')
plt.ylabel('百分比 (%)')
plt.xticks(rotation=0)
for i in ax2.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax2.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()


companyStagePercentageIT = companyStagePercentageIT.reindex(companyStagePercentageAI.index, fill_value=0)
difference = companyStagePercentageAI - companyStagePercentageIT
colors = ['green' if x < 0 else 'red' for x in difference]
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业部分公司所在阶段差异图(百分比）')
plt.xlabel('公司阶段')
plt.ylabel('百分比 (%)')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.9
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图12. AIGC与IT行业部分公司所在阶段差异图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图12. AIGC与IT行业部分公司所在阶段差异图(百分比）.png',dpi=300)
plt.show()


'''
companyStageCount = df.groupby('brandStageName').size().sort_values(ascending=False)
plt.figure(figsize=(10, 8))
companyStageCount.plot(kind='bar')
plt.title('大模型行业部分公司阶段柱状图')
plt.xlabel('公司阶段')
plt.ylabel('数量')
plt.show()
'''


'''
plt.figure(figsize=(10, 8))
companyStageCount.plot(kind='pie', labels=None, startangle=140)
plt.legend(labels=companyStageCount.index, title="brandStageName", loc='center left', bbox_to_anchor=(1, 0.5))
plt.title('大模型行业部分公司阶段图')
plt.ylabel('')
plt.show()
'''



