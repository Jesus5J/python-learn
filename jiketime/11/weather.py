"""
    根据你所在地区的气温、天气，使用 Excel 工具绘制一张天气和气温变化图表
"""
import pandas as pd
import requests, pandas, matplotlib.pyplot
from bs4 import BeautifulSoup

# 抓取天气情况
url = 'https://www.tianqi.com/chengdu/30/'

def getHTMLtext(url):
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36,"}
    try:
        r = requests.get(url,timeout=30,headers=headers)
        r.raise_for_status()
        r.encoding = r.apparent_encoding
        print("成功访问")
        return r.text
    except:
        print("访问失败")
        return ""

# 解析数据
def get_content(html):
    final = []
    body = BeautifulSoup(html, 'html.parser').body
    # print(body)
    ul = body.find('ul', {'class': 'weaul'})
    li = ul.find_all('li')
    i = 0
    for day in li:
        if i < 30 and i > 0:
            temp = []
            date = day.find(attrs={'class': 'fl'}).string
            temp.append(date)
            inf = day.find_all(attrs={'class': 'weaul_z'})
            temp.append(inf[0].string)
            tem = inf[1].find_all('span')
            tem_low = tem[0].string
            tem_high = tem[1].string
            temp.append(tem_low)
            temp.append(tem_high)
            final.append(temp)
        i = i + 1
    return final

html_text = getHTMLtext(url)
data = get_content(html_text)
print(data)

# df = pd.DataFrame({
#     'date':dates,
#     'high_temp':high_temps,
#     'low_temp':low_temps
# })
# print(df)