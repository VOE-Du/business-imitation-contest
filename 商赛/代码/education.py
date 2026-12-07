import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import re
import numpy as np

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')
dt['jobdegree'] = dt['jobdegree'].replace('统招本科', '本科')
dt['jobdegree'] = dt['jobdegree'].replace('不限学历', '学历不限')


#绘制学历饼图
educationStatisticsAIGC = df['jobDegree'].value_counts()
educationStatisticsAIGC.plot(kind='pie', labels=None, startangle=140,autopct='%1.1f%%')
plt.legend(labels=educationStatisticsAIGC.index, title="jobDegree")
#plt.title('AIGC人才的学历要求饼图')、
plt.subplots_adjust(bottom=0)
plt.figtext(0.5, 0.01, '图1. AIGC人才的学历要求饼图', ha='center', va='bottom', fontsize=12)
plt.ylabel('')
plt.savefig('图1. AIGC人才的学历要求饼图.png',dpi=300)
plt.show()


AIper = (educationStatisticsAIGC/educationStatisticsAIGC.sum())*100
educationStatisticsIT = dt['jobdegree'].value_counts()
ITper = (educationStatisticsIT/educationStatisticsIT.sum())*100


AIper = AIper.drop('高中', errors='ignore')
ITper = ITper.drop('高中', errors='ignore')

'''
educationStatisticsIT.plot(kind='pie', labels=None, startangle=140)
plt.legend(labels=educationStatisticsIT.index, title="jobdegree")
plt.title('IT人才的学历要求饼图')
plt.ylabel('')
plt.show()
'''


difference = AIper-ITper
colors = ['green' if x < 0 else 'red' for x in difference]
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业招聘对学历的要求差异图(百分比）')
plt.xlabel('学历要求')
plt.ylabel('公司数量(百分比）')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-1
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.2)
plt.figtext(0.5, 0.01, '图2. AIGC与IT行业招聘对学历的要求差异图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图2. AIGC与IT行业招聘对学历的要求差异图(百分比）.png',dpi=300)
plt.show()


#差异检测
#AI1与IT1存在显著差异
#AI2与IT2存在显著差异
#AIGC与IT行业招聘学历时，低学历中AIGC与IT存在显著差异，高学历也是。根据差异图可知AIGC学历门槛更高
AI1 = df['jobDegree'].isin(['本科', '硕士'])
AI2 = df['jobDegree'].isin(['大专', '学历不限'])

IT1 = dt['jobdegree'].isin(['本科', '硕士'])
IT2 = dt['jobdegree'].isin(['大专', '学历不限'])
# 假设有两个列表list1和list2，它们是独立样本
list1 = list(AI2)
list2 = list(IT2)
t_stat, p_value = stats.ttest_ind(list1, list2)
print(f"t-statistic: {t_stat}, p-value: {p_value}")
if p_value < 0.05:
    print("两个列表之间存在显著差异。")
else:
    print("两个列表之间没有显著差异。")




