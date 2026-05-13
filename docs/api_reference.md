# API 参考

## TextGenerator

AI驱动的金融文档初稿生成器。

### 方法

#### `generate_draft(doc_type: str, topic: str) -> str`

根据文档类型和主题生成初稿。

**参数：**
- `doc_type` (str): 文档类型，如 "投资分析报告"
- `topic` (str): 文档主题

**返回：**
- str: 生成的文档初稿

**示例：**
```python
generator = TextGenerator()
result = generator.generate_draft("投资分析报告", "新能源汽车行业")
```

---

## GrammarChecker

金融文本语法和术语检查器。

### 方法

#### `check_text(text: str) -> List[Dict]`

检查文本并返回错误列表。

**参数：**
- `text` (str): 待检查的文本

**返回：**
- List[Dict]: 错误列表，每项包含错误位置、类型和建议修改

**示例：**
```python
checker = GrammarChecker()
errors = checker.check_text("贵司上月营收较去年同期增长15%")
```

---

## ComplianceChecker

金融合规性检查器。

### 方法

#### `check_compliance(text: str) -> List[str]`

检查文本合规性。

**参数：**
- `text` (str): 待检查的文本

**返回：**
- List[str]: 合规问题列表，无问题时返回空列表

**示例：**
```python
compliance = ComplianceChecker()
issues = compliance.check_compliance("本报告不构成任何投资建议")
```

---

## TextOptimizer

金融文本优化器。

### 方法

#### `optimize_text(text: str) -> str`

优化文本的可读性和专业性。

**参数：**
- `text` (str): 待优化的文本

**返回：**
- str: 优化后的文本

**示例：**
```python
optimizer = TextOptimizer()
optimized = optimizer.optimize_text("公司赚了很多钱")
```

---

## 模块导入

```python
from src.ai_models.text_generator import TextGenerator
from src.text_processing.grammar_checker import GrammarChecker
from src.text_processing.compliance_checker import ComplianceChecker
from src.text_processing.text_optimizer import TextOptimizer
```