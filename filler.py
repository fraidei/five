from docx import Document

def fill_template(template_path, output_path, data_dict):
    """
    读取模版，根据 data_dict 替换占位符，保存为 output_path。
    占位符格式为 {{key}}。
    """
    try:
        doc = Document(template_path)
        
        # 统计填充次数
        fill_count = 0

        def process_paragraph(paragraph):
            nonlocal fill_count
            # 简单判断是否有占位符
            if '{{' in paragraph.text:
                # 尝试在 Run 级别替换（保留格式）
                replaced_in_run = False
                for run in paragraph.runs:
                    original_text = run.text
                    new_text = original_text
                    for key, value in data_dict.items():
                        placeholder = f"{{{{{key}}}}}"
                        if placeholder in new_text:
                            new_text = new_text.replace(placeholder, value)
                    
                    if new_text != original_text:
                        run.text = new_text
                        replaced_in_run = True
                        fill_count += 1
                
                # 如果 Run 级别没找到完整的占位符（可能被切分了），则进行段落级粗暴替换
                # 注意：这会丢失该段落内部分文字的特殊格式（如加粗、颜色）
                if not replaced_in_run:
                    original_text = paragraph.text
                    new_text = original_text
                    for key, value in data_dict.items():
                        placeholder = f"{{{{{key}}}}}"
                        if placeholder in new_text:
                            new_text = new_text.replace(placeholder, value)
                    
                    if new_text != original_text:
                        paragraph.text = new_text
                        fill_count += 1

        # 1. 遍历文档段落
        for para in doc.paragraphs:
            process_paragraph(para)

        # 2. 遍历所有表格
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    for para in cell.paragraphs:
                        process_paragraph(para)
        
        doc.save(output_path)
        print(f"填充完成，共填充 {fill_count} 处内容。保存至: {output_path}")
        return True

    except Exception as e:
        print(f"填充模版失败: {e}")
        return False
