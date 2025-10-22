from pathlib import PurePath,Path
# linux系统绝对路径/开始
# windows系统绝对路径c:
p = Path('.')# 传入地址

# files = []
# for p in p.iterdir():
#     if PurePath(p).match('*.xlsx'):
#         files.append(p)
files = [x for x in p.iterdir() if PurePath(x).match('*.xlsx')]
print(files) # WindowsPath('sample.xlsx')

from openpyxl import load_workbook
for file in files:
    wb = load_workbook(file)
    ws = wb.active
    for row in ws.iter_rows():
        for cell in row:
            print(cell.value)

# 打开一个文件
wb = load_workbook(file)
ws = wb.active
for row in ws.iter_rows():
    for cell in row:
        print(cell.value)
        # todo 进行拆分操作
        wb2 = load_workbook(file)
        ws2 = wb2.active