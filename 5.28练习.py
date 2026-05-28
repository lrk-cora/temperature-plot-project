
# file_path = r'D:\李柔柯\python学习\我的笔记.txt'
# with open(file_path, 'w', encoding='utf-8') as f:
#     f.write('这是我用python新建的文件\n')
#     f.write('用的是VScode\n')
#     f.write('''代码为：file_path = r'D:\李柔柯\python学习\我的笔记.txt'\n
#             with open(file_path, 'w', encoding='utf-8') as f:\n
#             f.write('这是我用python新建的文件')''')

# file_path2 = r'D:\李柔柯\python学习\成绩.csv'
# with open(file_path2, 'w', encoding='utf-8-sig') as c:
#     c.write('姓名,科目,分数\n')
#     c.write('李柔柯,Python,90\n')
#     c.write('李柔柯,数学,85\n')
#     c.write('李柔柯,英语,92\n')

# import pandas as pd
# data = {'姓名': ['李柔柯', '李柔柯', '李柔柯'], 
#         '科目': ['python', '数学', '英语'], 
#         '分数': [90, 85, 92]}
# df = pd.DataFrame(data)
# file_path3 = r'D:\李柔柯\python学习\成绩2.csv'
# df.to_csv(file_path3, index=False, encoding='utf-8-sig')

# import pandas as pd
# import numpy as np

# # 生成测试数据（模拟室内种植的温湿度数据）
# data = {
#     "时间": pd.date_range("2026-05-01", periods=100, freq="h"),
#     "温度": np.random.normal(25, 3, 100),
#     "湿度": np.random.normal(60, 10, 100),
#     "光照": np.random.randint(0, 1000, 100)
# }
# df = pd.DataFrame(data)
# file_path = r'D:\李柔柯\python学习\种植数据.csv'
# df.to_csv(file_path, index=False, encoding="utf-8-sig")
# print("测试数据已生成！")

# df_read = pd.read_csv('种植数据.csv')

# hot_data = df_read[df_read['温度'] > 30]
# # print(hot_data)

# # print(df_read['温度'].mean())
# # print(df_read['湿度'].max())
# # print(df_read['光照'].min())
# file_path2 = r'D:\李柔柯\python学习\高温记录.csv'
# hot_data.to_csv(file_path2, index=False, encoding='utf-8-sig')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# ---------------------- 1. 造数据（时间+温度+湿度）----------------------
df = pd.DataFrame({
    "时间": pd.date_range("2026-05-01", periods=48, freq="h"),  # 48小时
    "温度": np.random.normal(loc=25, scale=3, size=48),
    "湿度": np.random.normal(loc=60, scale=5, size=48)
})

# 故意加几个缺失值，方便练习
df.loc[5:7, "温度"] = np.nan   # 第5-7行温度空
df.loc[20, "湿度"] = np.nan

print("=== 原始数据（前10行）===")
print(df.head(21))
print("缺失值统计：")
print(df.isnull().sum())

# ---------------------- 2. 缺失值处理：两种方式都演示 ----------------------

# 方式A：dropna() —— 删除含空值的行
df_drop = df.dropna()
print("\n=== 删除空值后行数：", len(df_drop))

# 方式B：fillna() —— 用均值填充温度，用前向填充湿度
df_fill = df.copy()
df_fill["温度"] = df_fill["温度"].fillna(df_fill["温度"].mean())  # 均值填充
df_fill["湿度"] = df_fill["湿度"].ffill()      # 前向填充

print("\n=== 填充后数据（前10行）===")
print(df_fill.head(10))

# ---------------------- 3. matplotlib 画「温度随时间变化折线图」 ----------------------
#plt.figure(figsize=(12, 5))

# 用填充后的数据画图
plt.plot(df_fill["时间"], df_fill["温度"], 
         color="#ff6666", marker="o", markersize=4, linewidth=1.5)

plt.title("温度随时间变化曲线（含缺失值填充）", fontsize=14)
plt.xlabel("时间")
plt.ylabel("温度 (℃)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()