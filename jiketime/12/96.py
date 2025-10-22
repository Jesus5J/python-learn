"""
    将word中的表格写入excel当中
"""
from docx import Document
from openpyxl.workbook import Workbook

document = Document('./sample.docx')
# 获取word中的所有表格
tables = document.tables
data_row = []
data_cell = []
for t in tables:
    for row in t.rows:
        for cell in row.cells:
            # print(cell.text)
            data_cell.append(cell.text)
        data_row.append(data_cell)
        # 一行遍历完后将data_cell重置为一个新的空列表，
        data_cell = []
        """
        推导式表达
        data_cell = [cell.text for cell in row.cells]
        data_row.append(data_cell)
        """

print(data_row)

from openpyxl import load_workbook
wb = Workbook()
ws = wb.active

for line in data_row:
    ws.append(line)

wb.save('./sample2.xlsx')
