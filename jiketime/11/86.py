import requests
"""
    解析信息
"""
url = 'https://time.geekbang.org/resource?plus=0&m=0&d=3&c=12&sort=2&order=desc'
url2 = 'https://time.geekbang.org/serv/v3/product/infos'
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36","Referer": "https://time.geekbang.org"}

data = {"ids":[100008801],"with_first_articles":False}
r = requests.get(url,headers=headers)
r2 = requests.post(url2,headers=headers,json=data)
# r.text
datas = r2.json()
print(datas)
# 单独解析
name = datas['data']['infos'][0]['author']['name']
print(name)

title = datas["data"]["infos"][0]["title"]
print(title)

count = datas["data"]["infos"][0]["extra"]["sub"]["count"]
print(f"订阅数 {count}")

# print(r.status_code) # 返回的状态码
# print(r.headers) # 返回的头
# print(r.headers['content-type'])
# # print(r.encoding)
# print(r.text)