import argparse
# 执行方式 python.exe 
parser = argparse.ArgumentParser(description="这是一个测试脚本")
# -number 表示 该参数是可选参数
parser.add_argument("-number1",type=int,default=10,help="第一个数字")
parser.add_argument("-number2",type=int,default=20,help="第二个数字")

args = parser.parse_args()

print(f"你输入的两个数之和是{args.number1 + args.number2}")



