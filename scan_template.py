import os
import re
from docx import Document
from parser import load_basic_data, parse_technical_requirements

def scan_template_placeholders(template_path):
    """扫描 Word 文档中的所有 {{key}} 占位符"""
    doc = Document(template_path)
    placeholders = set()
    pattern = re.compile(r'\{\{(.*?)\}\}')

    def extract_from_text(text):
        matches = pattern.findall(text)
        for match in matches:
            placeholders.add(match.strip())

    # 扫描段落
    for para in doc.paragraphs:
        extract_from_text(para.text)

    # 扫描表格
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    extract_from_text(para.text)
    
    return placeholders

def main():
    print("--- 招标文件模版智能预览与校验 ---")
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, 'data')
    
    template_path = os.path.join(data_dir, 'template.docx')
    basic_data_path = os.path.join(data_dir, 'basic_data.xlsx')
    tech_req_path = os.path.join(data_dir, 'technical_requirements.txt')

    if not os.path.exists(template_path):
        print(f"错误：模版文件不存在 {template_path}")
        return

    # 1. 扫描模版
    print(f"正在扫描模版：{os.path.basename(template_path)} ...")
    placeholders = scan_template_placeholders(template_path)
    print(f"发现 {len(placeholders)} 个待填充项：{', '.join(placeholders)}\n")

    # 2. 加载数据源
    print("正在加载数据源...")
    basic_data = load_basic_data(basic_data_path)
    tech_content = parse_technical_requirements(tech_req_path)
    
    # 构造完整的数据源字典用于匹配
    all_data = basic_data.copy()
    # 特殊处理技术要求书，通常它对应一个特定的占位符，比如 'technical_requirements'
    # 这里我们假设如果提取到了内容，就认为 technical_requirements 有数据
    if tech_content:
        all_data['technical_requirements'] = "EXIST" # 仅用于标记存在

    # 3. 匹配与标记
    print("-" * 30)
    print(f"{'占位符 (Key)':<25} | {'来源分类':<10} | {'状态'}")
    print("-" * 30)

    for key in placeholders:
        source = "未知"
        status = "❌ 缺失"
        
        if key in basic_data:
            source = "基础数据"
            status = f"✅ 就绪 (值: {basic_data[key][:10]}...)"
        elif key == 'technical_requirements':
            source = "技术要求书"
            if tech_content:
                status = "✅ 就绪 (已提取标星项)"
            else:
                status = "⚠️ 无标星内容"
        
        print(f"{{{{{key}}}}}".ljust(25) + f" | {source:<10} | {status}")
    print("-" * 30)

if __name__ == "__main__":
    main()
