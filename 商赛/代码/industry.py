import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

#相同领域合并,替换
job_mapping = {
    '学术教育':['教育','在线教育','培训/辅导机构','学术/科研','学术','专利/商标/知识产权'],
    '销售':['批发/零售','新零售','日化','销售'],
    '广告':['广告营销','广告/公关/会展','运营商/增值服务'],
    '计算机':['计算机服务','计算机硬件','计算机软件','云计算/大数据'],
    '社交网络':['社交网络','社交网络与媒体'],
    '娱乐':['游戏','文化艺术/娱乐','音乐/视频/阅读'],
    '互联网':['互联网','移动互联网','通信/网络设备','网络安全','物联网',],
    '半导体':['电子/半导体/集成电路'],
    '公共事业':['政府/公共事业','公共事业'],
    '艺术':['工艺品/收藏品','文化艺术业','广播/影视','影视','广播/影视/录音'],
    '金融':['贸易/进出口','互联网金融','投资/融资','银行','基金','金融','科技金融'],
    '服务':['咨询','其他专业服务','其他生活服务','企业服务','培训服务','科技推广服务','酒店','数据服务'],
    '能源':['电力/热力/燃气/水利','新能源','新能源汽车','石化'],
    '物流':['物流/仓储','物业管理','货运/物流/仓储'],
    '智能':['人工智能','智能硬件'],
    '建筑':['房地产开发经营','房地产/建筑','装饰装修'],
    '网络安全':['信息安全','网络/信息安全'],
    '家具':['家具/家电/家居','家具/家居','家具'],
    '保险':['保险'],
    '服装':['服装/纺织'],
    '食品':['食品/饮料/酒水'],
    '造纸':['印刷/包装/造纸'],
    '工业':['工业自动化','仪器仪表/工业自动化','工程施工'],
    '交通':['交通/运输','汽车零部件及配件','汽车生产','汽车研发/制造','整车制造'],
    '设备':['办公用品/设备','航空/航天设备','机械/设备','电气机械/器材','通信设备'],

}
for standard_job, variants in job_mapping.items():
    for variant in variants:
        df.loc[df['brandIndustry'] == variant, 'brandIndustry'] = standard_job
        dt.loc[dt['brandindustry'] == variant, 'brandindustry'] = standard_job


businessFieldStatisticsAI = df.groupby('brandIndustry').size()
businessFieldStatisticsSortedAI = businessFieldStatisticsAI.sort_values(ascending=False)
AIper = (businessFieldStatisticsSortedAI/businessFieldStatisticsSortedAI.sum())*100

businessFieldStatisticsIT = dt.groupby('brandindustry').size()
businessFieldStatisticsSortedIT = businessFieldStatisticsIT.sort_values(ascending=False)
ITper = (businessFieldStatisticsSortedIT/businessFieldStatisticsSortedIT.sum())*100

plt.figure(figsize=(17,6))
ax1 = AIper.plot(kind='bar')
#plt.title('AIGC行业招聘公司所属领域领域统计图(百分比)')
plt.xlabel('领域名称')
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
plt.figtext(0.5, 0.01, '图33. 招聘AIGC岗位的公司所属领域统计图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图33. 招聘AIGC岗位的公司所属领域统计图(百分比).png',dpi=300)
plt.show()



ax2 = ITper.plot(kind='bar')
plt.title('IT行业招聘公司所属领域领域统计图(百分比)')
plt.xlabel('领域名称')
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
difference = difference.sort_values(ascending=False)
colors = ['green' if x < 0 else 'red' for x in difference]
plt.figure(figsize=(17,6))
ax3=difference.plot(kind = 'bar',color=colors)
plt.title('AIGC与IT行业招聘人员的职位差异图(百分比）')
plt.xlabel('职位名称')
plt.ylabel('数量(百分比）')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-1
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图34. 招聘AIGC与IT岗位的公司所属领域差异图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图34. 招聘AIGC与IT岗位的公司所属领域差异图(百分比).png',dpi=300)
plt.show()


# 保存结果到新的CSV文件
#jobNameAIGC.to_csv('test.csv', index=False)
