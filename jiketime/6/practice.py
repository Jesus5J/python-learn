"""
练习题，如果一个连接服务器的 connect() 函数支持了 8 个参数，
包括 IP 地址、端口、用户名、密码、HTTP 协议、HTTPS 协议、密钥。
这些参数实现连接服务器的方式如下：
IP 地址 用户名 密码 HTTP 协议
IP 地址 用户名 密码 HTTPS 协议
IP 地址 密钥 HTTP 协议
IP 地址 密钥 HTTPS 协议
IP 地址 端口 用户名 密码 HTTP 协议
IP 地址 端口 用户名 密码 HTTPS 协议
IP 地址 端口 密钥 HTTP 协议
IP 地址 端口 密钥 HTTPS 协议
请你根据这节课的提示，合理设计 connect() 函数，并将你的设计思路和函数定义（函数名称、参数、类型注解）写出来。
必填：IP 地址、用户名+密码 or 密钥、HTTP or HTTPS
选填：端口号
"""

def connect(ip:str,*auth_key,protocal,port):
    print(f"服务器地址：{protocal}://{ip}:{port} 权限：{auth_key}")

connect("127.0.0.1",'user',protocal='http',port=8080)

