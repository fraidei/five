import streamlit as st
import os
import pandas as pd
from parser import load_basic_data, parse_technical_requirements
from filler import fill_template
from scan_template import scan_template_placeholders
import shutil

# 设置页面配置
st.set_page_config(page_title="招标文件编制智能助手", layout="wide")

# 临时文件目录
UPLOAD_DIR = "temp_uploads"
OUTPUT_DIR = "temp_outputs"
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

def save_uploaded_file(uploaded_file):
    """保存上传的文件到临时目录"""
    if uploaded_file is not None:
        file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        return file_path
    return None

def main():
    st.title("📄 招标文件编制智能助手")
    st.markdown("---")

    # 侧边栏：文件上传
    st.sidebar.header("📂 1. 上传文件")
    
    template_file = st.sidebar.file_uploader("上传招标文件模版 (.docx)", type=['docx'])
    tech_req_file = st.sidebar.file_uploader("上传技术要求书 (.txt)", type=['txt'])
    basic_data_file = st.sidebar.file_uploader("上传基础数据 (.xlsx)", type=['xlsx'])

    # 初始化 session state
    if 'analysis_done' not in st.session_state:
        st.session_state.analysis_done = False
    if 'generated_file' not in st.session_state:
        st.session_state.generated_file = None

    # 主区域
    col1, col2 = st.columns([1, 1])

    with col1:
        st.header("🔍 2. 模版预览与校验")
        
        if template_file:
            # 保存模版文件
            template_path = save_uploaded_file(template_file)
            st.info(f"模版已加载: {template_file.name}")
            
            if st.button("开始分析模版"):
                with st.spinner("正在扫描模版占位符..."):
                    placeholders = scan_template_placeholders(template_path)
                    st.session_state.placeholders = placeholders
                    st.session_state.analysis_done = True
                    st.session_state.template_path = template_path
        else:
            st.warning("请先上传招标文件模版")

    # 分析结果展示
    if st.session_state.analysis_done:
        st.markdown("### 分析结果")
        
        # 准备数据源进行匹配
        basic_data = {}
        tech_content = ""
        
        if basic_data_file:
            basic_data_path = save_uploaded_file(basic_data_file)
            basic_data = load_basic_data(basic_data_path)
        
        if tech_req_file:
            tech_req_path = save_uploaded_file(tech_req_file)
            tech_content = parse_technical_requirements(tech_req_path)

        # 构建展示表格
        table_data = []
        for key in st.session_state.placeholders:
            source = "未知"
            status = "❌ 缺失"
            sample = ""
            
            if key in basic_data:
                source = "基础数据"
                status = "✅ 就绪"
                sample = str(basic_data[key])[:20] + "..." if len(str(basic_data[key])) > 20 else str(basic_data[key])
            elif key == 'technical_requirements':
                source = "技术要求书"
                if tech_content:
                    status = "✅ 就绪"
                    sample = "已提取标星项"
                else:
                    status = "⚠️ 无标星内容"
            
            table_data.append({
                "占位符": f"{{{{{key}}}}}",
                "来源": source,
                "状态": status,
                "预览值": sample
            })
            
        df = pd.DataFrame(table_data)
        st.dataframe(df, use_container_width=True)

        # 生成部分
        st.markdown("---")
        st.header("🚀 3. 生成文件")
        
        can_generate = True
        # 简单检查是否有缺失项 (可选：是否强制要求所有项都有值)
        # missing_items = [item for item in table_data if "❌" in item['状态']]
        # if missing_items:
        #     st.warning(f"注意：有 {len(missing_items)} 个占位符未找到对应数据，将保持原样。")
        
        if st.button("一键生成招标文件", type="primary"):
            output_filename = f"generated_{template_file.name}"
            output_path = os.path.join(OUTPUT_DIR, output_filename)
            
            # 准备完整数据
            full_data = basic_data.copy()
            if tech_content:
                full_data['technical_requirements'] = tech_content
            
            with st.spinner("正在生成文档..."):
                success = fill_template(st.session_state.template_path, output_path, full_data)
                
                if success:
                    st.success("文件生成成功！")
                    st.session_state.generated_file = output_path
                else:
                    st.error("生成失败，请检查后台日志。")

        # 下载部分
        if st.session_state.generated_file and os.path.exists(st.session_state.generated_file):
            with open(st.session_state.generated_file, "rb") as f:
                st.download_button(
                    label="📥 下载生成的招标文件",
                    data=f,
                    file_name=os.path.basename(st.session_state.generated_file),
                    mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                )

if __name__ == "__main__":
    main()
