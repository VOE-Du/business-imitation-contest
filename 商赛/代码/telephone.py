import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

noneAI = df["电话"].isna().sum()
noneIT = dt["电话"].isna().sum()

total = 234

haveAI = total - noneAI
haveIT = total - noneIT

sizesAI = [noneAI,haveAI]
labelsAI = ['未知', '可知']
plt.pie(sizesAI, labels=labelsAI, autopct='%1.1f%%')
plt.axis('equal')
#plt.title('AIGC行业招聘公司是否留下联系方式(电话)')
plt.subplots_adjust(bottom=0.1)
plt.figtext(0.5, 0.01, '图17. 招聘AIGC行业的公司是否留下联系方式（电话）', ha='center', va='bottom', fontsize=12)
plt.savefig('图17. 招聘AIGC行业的公司是否留下联系方式（电话）.png',dpi=300)
plt.show()



havePer = (haveAI - haveIT) / 234 * 100
nonePer = (noneAI - noneIT) / 234 * 100


data = pd.DataFrame({
    '有联系方式(电话)': [havePer],
    '无联系方式(电话)': [nonePer]
}, index=['百分比'])

#print(data)

ax = data.plot(kind='bar')
#plt.title('AIGC与IT行业招聘公司是否留下联系方式对比图(电话)')
plt.xlabel('是否留有联系方式')
plt.ylabel('占比 (AIGC数量-IT数量) (百分比)')
plt.xticks(ticks=[0], labels=['差异百分比'])  # 设置x轴标签
plt.legend(title='联系方式')
for i in ax.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.7
    ax.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.xticks(rotation=0)
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图18. 招聘AIGC与IT行业的公司是否留下联系方式对比图（电话）', ha='center', va='bottom', fontsize=12)
plt.savefig('图18. 招聘AIGC与IT行业的公司是否留下联系方式对比图（电话）.png',dpi=300)
plt.show()


'''
sizesIT = [noneIT,haveIT]
labelsIT = ['unknown', 'known']
plt.pie(sizesIT, labels=labelsIT, autopct='%1.1f%%')
plt.axis('equal')  # 使饼图保持圆形
plt.title('IT行业招聘公司是否留下联系方式')
plt.show()

'''