import pandas as pd
import matplotlib.pyplot as plt
import re

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
# 设置显示所有行
#pd.set_option('display.max_rows', None)
df = pd.read_excel('dataAIGCAll.xlsx')
dt = pd.read_excel('dataITAll.xlsx')

bossTitleMapping = {
    '助理': ['AC','总监助理','助理', '招聘助理','行政助理','人事助理','行政人力部助理'],
    'HR': ['HR', 'HRBP','人资部','HRBP Leader','HRM','HRD','HRBP招聘经理','HRBP人事主管','HRBP高级经理','HR.招聘专员','HR经理','人力资源经理HRM','hr','招聘HR','人事经理HR','hrbp','校招HR','人力资源HRBP','研发HRBP','人事专员HR','人力资源经理','人力','人力资源专家','人力资源','行政人事','人事主管','人事经理','人事专员','人事','招聘总监','资深招聘经理','人事部经理','人力行政主管','人才发展专家','人资经理','人资专员','人力资源总监','人事总监','人事行政经理','校园招聘经理','招聘专家','招聘','招聘专员','招聘主管','招聘者','招聘经理','资源专员','自动化所HR','招聘负责人','人力资源主管','人力资源伙伴(HRBP)','招聘经理/主管','招聘岗','人力资源副经理','高级招聘专员','人力资源管理','高级人力经理','高级招聘专家','人力资源资深主管','高级招聘经理',' 人力资源总监',' 招聘主管','行政人事经理','HRMO','HRBP主管','东风日产乘用车公司人事总务部人力规划科 招聘主管','招聘专员/助理','招聘培训专员','招聘配置岗','Recruiter','Assistant HRM','寻访员(R)'],
    'CEO':['创始人＆CEO','创始人','CEO','创始人CEO','创始人 CEO','首席执行官','ceo'],
    '猎头':['资深顾问(SC)','猎头','猎头顾问'],
    '技术人员':['软件工程师','高级研发工程师','资深工程师','工程师','AI软件工程师','AI应用研发工程师','Java开发工程师','工程师','软件测试工程师','软件开发工程师','算法工程师','算法开发工程师','资深研发工程师','主任工程师','地图产品设计师','技术人员','技术主管','技术中台架构师','专家','技术经理','后端架构师','技术','高级算法专家','技术总监','研发中心经理','算法研究员','中电信数智公司研发经理','开发','产品','设计师','首席架构师','项目负责人','物联网解决方案事业部副总','PL'],
    '经理':['总经理/董事长','汽车网络安全事业部总经理','产品经理','项目经理/主管','项目经理','部门经理','副总经理','经理','数据分析经理','总经理','招聘与配置高级业务经理'],
    '总监':['设计总监','大区销售总监','总监','销售总监','行政总监','产品总监','部门总监','课程总监','执行总监','平台总监','运营总监'],
    '主管':['主管','项目主管','运营主管','行政经理/主管/办公室主任'],
    '行政':['行政','行政综合部文员'],
    '员工':['店员','后勤']
}
for standard_title, variants in bossTitleMapping.items():
    for variant in variants:
        df.loc[df['bossTitle'] == variant, 'bossTitle'] = standard_title
        dt.loc[dt['bosstitle'] == variant, 'bosstitle'] = standard_title


bossTitleCountAIGC = df['bossTitle'].value_counts()
bossTitleCountIT = dt['bosstitle'].value_counts()
AIper = (bossTitleCountAIGC/bossTitleCountAIGC.sum())*100
ITper = (bossTitleCountIT/bossTitleCountIT.sum())*100

ax1 = AIper.plot(kind='bar')
#plt.title('AIGC行业招聘人员的职位柱状图(百分比)')
plt.xlabel('职位名称')
plt.ylabel('数量(百分比)')
plt.xticks(rotation=0)
for i in ax1.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.3
    ax1.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图9. AIGC行业招聘人员的职位柱状图(百分比)', ha='center', va='bottom', fontsize=12)
plt.savefig('图9. AIGC行业招聘人员的职位柱状图(百分比).png',dpi=300)
plt.show()

ax2 = ITper.plot(kind='bar')
plt.title('IT行业招聘人员的职位柱状图(百分比)')
plt.xlabel('职位名称')
plt.ylabel('数量(百分比)')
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
#plt.title('AIGC与IT行业招聘人员的职位差异图(百分比）')
plt.xlabel('职位名称')
plt.ylabel('数量(百分比）')
plt.xticks(rotation=0)
for i in ax3.patches:
    height = i.get_height()
    if height > 0:
        label_position = height
    else:
        label_position = height-0.3
    ax3.text(i.get_x() + i.get_width() / 2, label_position, f'{height:.2f}%', ha='center', va='bottom')
plt.subplots_adjust(bottom=0.15)
plt.figtext(0.5, 0.01, '图10. AIGC与IT行业招聘人员的职位差异图(百分比）', ha='center', va='bottom', fontsize=12)
plt.savefig('图10. AIGC与IT行业招聘人员的职位差异图(百分比）.png',dpi=300)
plt.show()