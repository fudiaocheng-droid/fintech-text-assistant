# 用户指南

## 功能概览

金融科技文本助手提供四大核心功能，通过Web界面或命令行调用。

### 1. 智能初稿生成

根据给定的文档类型和主题，自动生成专业金融文档初稿。

**支持的文档类型：**
- 投资分析报告
- 风险评估报告
- 合规审查报告
- 市场分析报告

**使用示例：**
```python
from src.ai_models.text_generator import TextGenerator

generator = TextGenerator()
result = generator.generate_draft("投资分析报告", "创业板科技股趋势分析")
print(result)
```

### 2. 专业文稿纠错

对金融文本进行语法、拼写和术语准确性检查。

**检查内容：**
- 语法错误
- 拼写错误
- 金融术语使用准确性
- 上下文语义一致性

**使用示例：**
```python
from src.text_processing.grammar_checker import GrammarChecker

checker = GrammarChecker()
errors = checker.check_text("贵司上月营收较去年同期增长15%，显示良好的成长势头。")
for error in errors:
    print(f"问题: {error}")
```

### 3. 合规性检查

验证文本是否符合金融监管要求，识别潜在合规风险。

**检查项：**
- 监管要求符合性
- 风险提示完整性
- 信息披露规范性

**使用示例：**
```python
from src.text_processing.compliance_checker import ComplianceChecker

compliance = ComplianceChecker()
issues = compliance.check_compliance("本报告仅供投资者参考，不构成投资建议。")
if issues:
    for issue in issues:
        print(f"合规问题: {issue}")
```

### 4. 文本优化

提升金融文本的可读性和专业性。

**优化方向：**
- 句式结构优化
- 专业术语规范化
- 表达准确性提升

**使用示例：**
```python
from src.text_processing.text_optimizer import TextOptimizer

optimizer = TextOptimizer()
optimized = optimizer.optimize_text("公司赚了很多钱")
print(optimized)
```

## Web界面操作

启动 `streamlit run src/ui/app.py` 后：

1. **初稿生成**：选择文档类型 → 输入主题 → 点击"生成初稿"
2. **文稿纠错**：输入文本 → 点击"开始检查" → 查看错误列表
3. **合规检查**：输入文本 → 点击"合规检查" → 查看问题警告
4. **文本优化**：输入文本 → 点击"优化文本" → 对比原文与优化后文本