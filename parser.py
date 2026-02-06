import pandas as pd
from docx import Document

def load_basic_data(filepath):
    """
    加载基础数据 Excel 文件，返回字典格式的数据。
    假设 Excel 有两列：Key 和 Value。
    """
    try:
        df = pd.read_excel(filepath)
        # 简单检查列名，如果不是 Key/Value，尝试使用前两列
        if 'Key' not in df.columns or 'Value' not in df.columns:
             data_dict = dict(zip(df.iloc[:, 0], df.iloc[:, 1]))
        else:
            data_dict = dict(zip(df['Key'], df['Value']))
        
        # 转换为字符串，避免替换时出错
        return {str(k): str(v) for k, v in data_dict.items()}
    except Exception as e:
        print(f"加载基础数据失败: {e}")
        return {}

def parse_technical_requirements(filepath):
    """
    解析技术要求书文件（支持 .txt 和 .docx），提取标星（*）项内容。
    """
    starred_items = []
    try:
        if filepath.lower().endswith('.docx'):
            doc = Document(filepath)
            for para in doc.paragraphs:
                stripped_line = para.text.strip()
                if stripped_line.startswith('*'):
                    starred_items.append(stripped_line[1:].strip())
        else:
            # 默认尝试按文本文件读取
            with open(filepath, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                for line in lines:
                    stripped_line = line.strip()
                    if stripped_line.startswith('*'):
                        # 去掉开头的 * 并添加到列表
                        starred_items.append(stripped_line[1:].strip())
        
        # 将提取的内容拼接成一个字符串，或者根据需求返回列表
        # 这里为了填充 {{technical_requirements}}，拼接为带换行的字符串
        return "\n".join([f"- {item}" for item in starred_items])
    except Exception as e:
        print(f"解析技术要求书失败: {e}")
        return ""
