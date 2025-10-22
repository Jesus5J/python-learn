from concurrent.futures import ThreadPoolExecutor
import concurrent.futures
import urllib

URLS = ['http://www.baidu.com',
        'http://www.baidu.com',
        'http://www.baidu.com',
        'http://www.baidu.com',
        'http://www.baidu.com',
        'http://www.baidu.com'
]

def load_url(url,timeout):
    with urllib.request.urlopen(url,timeout=timeout) as conn:
        return conn.read()

# 并行度
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
    # 创建Future到URL的映射
    # submit(要执行的函数,传递给函数的参数1,传递给函数的参数2)
    # future = executor.submit(load_url,url,60)
    # 形成映射 future:url
    future_to_url = {executor.submit(load_url,url,60):url for url in URLS}
    print(future_to_url)
    # 等待任务完成并处理结果
    for future in concurrent.futures.as_completed(future_to_url):
        url = future_to_url[future] # 通过Future获取对应的URL
        try:
            data = future.result()
        except Exception as exc:
            print('%r generated an exception: %s' % (url, exc))
        else:
            print('%r page is %d bytes' % (url, len(data)))
