# 招标文件编制智能助手

这是一个自动化的招标文件编制工具，能够根据提供的模版、技术要求书和基础数据，智能填充生成最终的招标文件。

## 功能特性

1. **模版解析**：支持 `.docx` 格式的招标文件模版。
2. **数据源支持**：
   - **基础数据**：Excel/CSV 表格数据，直接填充。
   - **技术要求书**：文本/文档，支持解析提取“标星”项内容进行填充。
3. **智能填充**：
   - 文本占位符替换。
   - 表格数据自动插入。

## 使用方法

1. 安装依赖：
   ```bash
   python3 -m pip install -r requirements.txt --trusted-host pypi.org --trusted-host pypi.python.org --trusted-host files.pythonhosted.org
   ```

2. 准备数据：
   - `data/template.docx`: 招标文件模版（使用 `{{key}}` 作为占位符）。
   - `data/technical_requirements.txt`: 技术要求书（使用 `*` 标记重要条款）。
   - `data/basic_data.xlsx`: 基础数据表。

3. 运行程序：
   ```bash
   python3 main.py
   ```
