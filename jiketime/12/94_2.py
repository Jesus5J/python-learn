from openpyxl import Workbook
from openpyxl.reader.excel import load_workbook
from docx import Document

wb = Workbook()
# 当前活动工作表
ws = wb.active

# 指定单元格赋值
ws['A1'] = 42

# 下一行追加写入1，2，3
ws.append([1, 2, 3])

# openpyxl 会自动识别 Python 类型并转换为相应的 Excel 类型
# 推荐都转str
import datetime
ws['A2'] = datetime.datetime.now()
ws['A3'] = str(datetime.datetime.now())

# 操作需要保存之后才会写入
wb.save('sample.xlsx')

wb = load_workbook('sample.xlsx')
ws = wb.active
# wb['Sheet1'] # 指定页面名字
# wb.worksheets[0] # 指定页面索引

# wb.sheetnames # 查看所有工作表名
cell_value = ws.cell(row=1, column=1).value
print(cell_value)
# 读取第一行
row_data = []
for cell in ws[1]:
    row_data.append(cell.value)
print(row_data)

# 读取第一列
column_data = []
for cell in ws['A']:
    column_data.append(cell.value)
print(column_data)

# 读取多行多列
# data_tuples=tuple(tuple(row) for row in ws['A1:C3'])

# 读取内容封装成元组
data_tuples = tuple(tuple(row) for row in ws.iter_rows(values_only=True))
print(data_tuples)
for record in data_tuples:
    print(f"记录: {record}")

# 创建文件及表格
# document = Document()
# table = document.add_table(rows=len(data_tuples),cols=len(data_tuples[0]))
#
# for row_idx,record in enumerate(data_tuples):
#     for col_idx,value in enumerate(record):
#         if value is not None:
#             table.cell(row_idx,col_idx).text=str(value)
#
# document.save('sample.docx')

