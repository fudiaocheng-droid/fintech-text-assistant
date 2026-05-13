"""
金融科技文本助手 - Web界面
使用Streamlit构建的用户界面
"""

import streamlit as st
from src.ai_models.text_generator import TextGenerator
from src.text_processing.grammar_checker import GrammarChecker
from src.text_processing.compliance_checker import ComplianceChecker
from src.text_processing.text_optimizer import TextOptimizer

def main():
    st.set_page_config(
        page_title="金融科技文本助手",
        page_icon="🤖",
        layout="wide"
    )

    st.title("🤖 金融科技文本助手")
    st.markdown("---")

    # 初始化组件
    if 'text_generator' not in st.session_state:
        st.session_state.text_generator = TextGenerator()
    if 'grammar_checker' not in st.session_state:
        st.session_state.grammar_checker = GrammarChecker()
    if 'compliance_checker' not in st.session_state:
        st.session_state.compliance_checker = ComplianceChecker()
    if 'text_optimizer' not in st.session_state:
        st.session_state.text_optimizer = TextOptimizer()

    # 创建标签页
    tab1, tab2, tab3, tab4 = st.tabs([
        "📝 初稿生成",
        "✍️ 文稿纠错",
        "🛡️ 合规检查",
        "🎨 文本优化"
    ])

    with tab1:
        st.header("📝 智能初稿生成")

        col1, col2 = st.columns([1, 2])

        with col1:
            doc_type = st.selectbox(
                "选择文档类型",
                ["投资分析报告", "风险评估报告", "合规审查报告", "市场分析报告"]
            )

            topic = st.text_input("输入主题", "股票市场趋势分析")

            if st.button("生成初稿"):
                with st.spinner("正在生成初稿..."):
                    result = st.session_state.text_generator.generate_draft(doc_type, topic)
                    st.session_state.draft_result = result

        with col2:
            st.subheader("生成结果")
            if 'draft_result' in st.session_state:
                st.text_area("初稿内容", st.session_state.draft_result, height=400)

                if st.button("复制到剪贴板"):
                    st.success("已复制到剪贴板！")

    with tab2:
        st.header("✍️ 专业文稿纠错")

        input_text = st.text_area("输入需要检查的文本", height=200)

        if st.button("开始检查") and input_text:
            with st.spinner("正在检查..."):
                errors = st.session_state.grammar_checker.check_text(input_text)

                if errors:
                    st.subheader("发现的问题")
                    for error in errors:
                        st.error(f"❌ {error}")
                else:
                    st.success("✅ 文本检查通过，未发现明显问题！")

    with tab3:
        st.header("🛡️ 合规性检查")

        compliance_text = st.text_area("输入需要合规检查的文本", height=200)

        if st.button("合规检查") and compliance_text:
            with st.spinner("正在进行合规检查..."):
                issues = st.session_state.compliance_checker.check_compliance(compliance_text)

                if issues:
                    st.subheader("合规问题")
                    for issue in issues:
                        st.warning(f"⚠️ {issue}")
                else:
                    st.success("✅ 合规检查通过！")

    with tab4:
        st.header("🎨 文本优化")

        optimize_text = st.text_area("输入需要优化的文本", height=200)

        if st.button("优化文本") and optimize_text:
            with st.spinner("正在优化..."):
                optimized = st.session_state.text_optimizer.optimize_text(optimize_text)

                col1, col2 = st.columns(2)
                with col1:
                    st.subheader("原文")
                    st.text(optimize_text)

                with col2:
                    st.subheader("优化后")
                    st.text(optimized)

if __name__ == "__main__":
    main()
