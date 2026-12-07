import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

dt['jobexperience'] = dt['jobexperience'].replace('1年以下', '1年以内')
dt['jobexperience'] = dt['jobexperience'].replace('一年以下', '1年以内')

dataAI = df['jobExperience'].value_counts()
AIper = (dataAI/dataAI.sum())*100
dataIT = dt['jobexperience'].value_counts()
ITper = (dataIT/dataIT.sum())*100

order = ['10年以上','5-10年','3-5年','1-3年','1年以内','在校/应届','经验不限']
AIper = AIper.reindex(order)
ax1 = AIper.plot(kind='bar')
#plt.title('AIGC行业招聘对工作经验的要求分布图(百分比）')
plt.xlabel('经历要求')
plt.ylabel('数量(百分比）')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.5
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.2)
plt.figtext(0.5, 0.01, '图3. AIGC行业招聘对工作经验的要求分布图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图3. AIGC行业招聘对工作经验的要求分布图(百分比）.png',dpi=300)
plt.show()

'''
ax2 = ITper.plot(kind='bar')
plt.title('IT行业招聘对工作经验的要求分布图(百分比）')
plt.xlabel('经历要求')
plt.ylabel('数量(百分比）')
plt.xticks(rotation=0)
for i in ax2.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height
    ax2.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.show()
'''




ITper = ITper.reindex(AIper.index, fill_value=0)
difference = AIper - ITper
colors = ['green' if x < 0 else 'red' for x in difference]
ax3=difference.plot(kind = 'bar',color=colors)
#plt.title('AIGC与IT行业招聘对工作经验的要求差异图(百分比）')
plt.xlabel('经历要求')
plt.ylabel('公司数量(百分比）')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.7
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.2)
plt.figtext(0.5, 0.01, '图4. AIGC与IT行业招聘对工作经验的要求差异图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图4. AIGC与IT行业招聘对工作经验的要求差异图(百分比）.png',dpi=300)
plt.show()



