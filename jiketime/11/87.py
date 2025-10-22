import requests


"""
    请求图片
"""
url = 'https://time.geekbang.org/resource?plus=0&m=0&d=3&c=12&sort=2&order=desc'
url2 = 'https://time.geekbang.org/serv/v3/product/infos'
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36","Referer": "https://time.geekbang.org"}
data = {"ids":[100085301,100063601,100023001,100026901,100008801,100002201,100061901,100053201],"with_first_articles":False}
# r = requests.get(url,headers=headers)
r2 = requests.post(url2,headers=headers,json=data)
# r.text
datas = r2.json()

# 传入图片地址进行下载
def download(url):
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    with open(f'imgs/{url.split("/")[-1]}', "wb") as f:
            f.write(response.content)

# 发送post请求获取信息
r2 = requests.post(url2,headers=headers,json=data)
images = []
datas = r2.json()
print(datas)
for d in datas["data"]["infos"]:
    images.append(d["author"]["avatar"])
    # print(d["author"]["avatar"])
    # download(d["author"]["avatar"])

# 采用线程池
from concurrent.futures import ThreadPoolExecutor
threadPool=ThreadPoolExecutor(max_workers=4,thread_name_prefix="down_")
for i in images:
    future = threadPool.submit(download,i)

threadPool.shutdown(wait=True)

