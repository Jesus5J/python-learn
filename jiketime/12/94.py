from docx import Document

document = Document()

document.add_heading('标题',0)

# 修改字体
p = document.add_paragraph('A plain paragraph having some ')
p.add_run('bold').bold = True # 加粗
p.add_run(' and some ')
p.add_run('italic').italic = True # 斜体

# 添加表格
table = document.add_table(rows=1,cols=3)
# 设置表首行
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Qty'
hdr_cells[1].text = 'Id'
hdr_cells[2].text = 'Desc'
# 示例数据
records = (
    (3,'101','Spam'),
    (7,'422','Eggs'),
    (4,'631','Spam,spam,eggs, and spam')
)
# 添加示例数据
for qty,id,desc in records:
    row_cells = table.add_row().cells
    row_cells[0].text = str(qty) # 只能传字符串，所以需要转换
    row_cells[1].text = id
    row_cells[2].text = desc

document.add_page_break()

# 保存文件名
document.save('test.docx')

