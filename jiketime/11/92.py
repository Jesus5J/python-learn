from matplotlib import pyplot as plt

beijing_temps = [22, 24, 25, 23, 22, 23, 24]
shanghai_temps = [26, 27, 28, 29, 28, 27, 26]

# 日期
dates = ['周一', '周二', '周三', '周四', '周五', '周六', '周日']

plt.figure()

# 绘制北京的气温变化曲线
plt.plot(dates,beijing_temps,label='北京')

#
plt.plot(dates,shanghai_temps,label='上海')

# 添加图例
plt.legend()
# 添加标题和轴标签
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.title('北京和上海一周内的气温变化')
plt.xlabel('日期')
plt.ylabel('温度')

plt.show()