import os
import pandas as pd
from docx import Document
from docx.shared import Pt

# Ensure data directory exists
if not os.path.exists('data'):
    os.makedirs('data')

# 1. Create Template (template.docx)
doc = Document()
doc.add_heading('招标文件', 0)

p = doc.add_paragraph('项目名称： {{项目名称}}')
p = doc.add_paragraph('招标编号： {{招标编号}}')
p = doc.add_paragraph('日期： {{日期}}')

doc.add_heading('一、 采购清单', level=1)
table = doc.add_table(rows=2, cols=2)
table.style = 'Table Grid'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = '物品名称'
hdr_cells[1].text = '预算单价'
row_cells = table.rows[1].cells
row_cells[0].text = '{{物品名称}}'
row_cells[1].text = '{{预算单价}}'

doc.add_heading('二、 技术要求', level=1)
doc.add_paragraph('以下是本项目的关键技术指标：')
doc.add_paragraph('{{技术要求}}')

doc.save('data/template.docx')
print("Created data/template.docx")

# 2. Create Basic Data (basic_data.xlsx)
data = {
    'Key': ['项目名称', '招标编号', '日期', '物品名称', '预算单价'],
    'Value': ['智能城市建设项目', 'BID-2023-001', '2023年10月20日', '高性能服务器', '50000']
}
df = pd.DataFrame(data)
df.to_excel('data/basic_data.xlsx', index=False)
print("Created data/basic_data.xlsx")

# 3. Create Technical Requirements (technical_requirements.docx)
tech_req_doc = Document()
tech_req_doc.add_heading('技术要求书', 0)

tech_req_doc.add_heading('1. 一般要求', level=1)
tech_req_doc.add_paragraph('*系统应支持7x24小时运行。')

tech_req_doc.add_heading('2. 性能要求', level=1)
tech_req_doc.add_paragraph('*系统响应时间不超过1秒。')
tech_req_doc.add_paragraph('系统支持1000并发用户。')
tech_req_doc.add_paragraph('*数据备份需每日进行。')

tech_req_doc.add_heading('3. 安全要求', level=1)
tech_req_doc.add_paragraph('所有数据传输需加密。')
tech_req_doc.add_paragraph('*用户密码需强加密存储。')

tech_req_doc.save('data/technical_requirements.docx')
print("Created data/technical_requirements.docx")
