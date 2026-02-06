import os
from parser import load_basic_data, parse_technical_requirements
from filler import fill_template

def main():
    print("--- 招标文件编制智能助手 ---")
    
    # 路径配置
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, 'data')
    
    template_path = os.path.join(data_dir, 'template.docx')
    basic_data_path = os.path.join(data_dir, 'basic_data.xlsx')
    tech_req_path = os.path.join(data_dir, 'technical_requirements.txt')
    output_path = os.path.join(data_dir, 'generated_bidding_document.docx')
    
    # 检查文件是否存在
    if not all(os.path.exists(p) for p in [template_path, basic_data_path, tech_req_path]):
        print("错误：缺少必要的数据文件，请先运行 setup_mock_data.py")
        return

    # 1. 加载基础数据
    print("正在加载基础数据...")
    basic_data = load_basic_data(basic_data_path)
    print(f"基础数据加载完成: {len(basic_data)} 条记录")

    # 2. 解析技术要求书（提取标星项）
    print("正在解析技术要求书...")
    tech_requirements_content = parse_technical_requirements(tech_req_path)
    print("技术要求书解析完成。")
    
    # 3. 合并数据
    # 将解析出的技术要求内容放入 'technical_requirements' 字段，对应模版中的 {{technical_requirements}}
    full_data = basic_data.copy()
    full_data['technical_requirements'] = tech_requirements_content
    
    # 4. 填充模版
    print("正在生成招标文件...")
    if fill_template(template_path, output_path, full_data):
        print(f"\n成功！文件已生成：{output_path}")
    else:
        print("\n生成失败。")

if __name__ == "__main__":
    main()
