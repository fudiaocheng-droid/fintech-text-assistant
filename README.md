# 金融科技文本助手 🤖

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

一个基于开源AI模型的金融科技文本处理工具，为金融从业者提供智能化的文档处理服务。

## ✨ 主要功能

### 🤖 智能初稿生成
- 基于FinBERT等金融领域专用模型
- 支持多种金融文档类型
- 提供专业术语建议

### ✍️ 专业文稿纠错
- 语法和拼写检查
- 金融术语准确性验证
- 上下文语义分析

### 🛡️ 合规性检查
- 实时合规政策检查
- 自动风险提示插入
- 监管要求符合性验证

### 🎨 文本优化
- 可读性优化建议
- 专业性增强
- 多版本对比生成

## 📋 使用步骤

### 第一步：环境准备

```bash
# 确保Python版本 >= 3.8
python --version

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或 venv\Scripts\activate  # Windows
```

### 第二步：安装依赖

```bash
# 克隆项目
git clone https://github.com/your-username/fintech-text-assistant.git
cd fintech-text-assistant

# 安装依赖
pip install -r requirements.txt
```

### 第三步：配置（如需要）

```bash
# 设置环境变量（可选）
export OPENAI_API_KEY="your-api-key"  # 如使用OpenAI模型
# 或
export HUGGINGFACE_API_KEY="your-api-key"  # 如使用HuggingFace模型
```

### 第四步：启动应用

**方式一：Web界面（推荐新手）**
```bash
streamlit run src/ui/app.py
```
然后在浏览器中访问 `http://localhost:8501`

**方式二：命令行使用**
```python
from src.ai_models.text_generator import TextGenerator
from src.text_processing.grammar_checker import GrammarChecker
from src.text_processing.compliance_checker import ComplianceChecker
from src.text_processing.text_optimizer import TextOptimizer

# 初始化组件
generator = TextGenerator()
checker = GrammarChecker()
compliance = ComplianceChecker()
optimizer = TextOptimizer()

# 生成初稿
result = generator.generate_draft("投资分析报告", "股票市场分析")

# 文稿纠错
errors = checker.check_text("您的文本内容")

# 合规检查
issues = compliance.check_compliance("待检查的文本")

# 文本优化
optimized = optimizer.optimize_text("待优化的文本")
```

## 📂 项目结构

```
fintech-text-assistant/
├── src/
│   ├── ai_models/           # AI模型相关
│   │   ├── text_generator.py
│   │   └── model_loader.py
│   ├── text_processing/     # 文本处理相关
│   │   ├── grammar_checker.py
│   │   ├── compliance_checker.py
│   │   └── text_optimizer.py
│   ├── ui/                  # 用户界面
│   │   └── app.py
│   └── utils/               # 工具函数
├── tests/                   # 测试文件
├── docs/                     # 文档
│   ├── user_guide.md        # 用户指南
│   ├── deployment_guide.md   # 部署指南
│   └── api_reference.md     # API参考
├── examples/                 # 使用示例
│   ├── sample_input.txt
│   └── sample_output.txt
├── README.md
├── LICENSE
├── requirements.txt
└── setup.py
```

## 🛠️ 技术栈

- **AI模型**: FinBERT, Chinese-Alpaca-Plus
- **开发框架**: LangChain, Transformers
- **Web界面**: Streamlit
- **文本处理**: LanguageTool, TextAttack
- **编程语言**: Python 3.8+

## 🤝 贡献指南

1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 📞 联系方式

如有问题或建议，请提交Issue或联系项目维护者。

## 🙏 致谢

感谢以下开源项目的支持：

- [HuggingFace Transformers](https://github.com/huggingface/transformers)
- [LangChain](https://github.com/langchain-ai/langchain)
- [Streamlit](https://github.com/streamlit/streamlit)
- [LanguageTool](https://github.com/languagetool-org/languagetool)