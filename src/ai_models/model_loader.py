"""
AI模型加载器
支持多种开源金融AI模型的加载和管理
"""

from typing import Optional
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM, AutoModel

class ModelLoader:
    """AI模型加载器"""

    def __init__(self):
        self.models = {}
        self.tokenizers = {}

    def load_finbert(self, model_path: Optional[str] = None):
        """加载FinBERT模型"""
        if model_path is None:
            model_path = "ProsusAI/finbert"  # 默认使用HuggingFace上的FinBERT

        try:
            tokenizer = AutoTokenizer.from_pretrained(model_path)
            model = AutoModel.from_pretrained(model_path)

            self.models['finbert'] = model
            self.tokenizers['finbert'] = tokenizer

            print(f"✅ FinBERT模型加载成功: {model_path}")
            return True
        except Exception as e:
            print(f"❌ FinBERT模型加载失败: {e}")
            return False

    def load_chinese_alpaca(self, model_path: Optional[str] = None):
        """加载Chinese-Alpaca模型"""
        if model_path is None:
            model_path = "ziqingyang/chinese-alpaca-plus-7b"  # 示例路径

        try:
            tokenizer = AutoTokenizer.from_pretrained(model_path)
            model = AutoModelForCausalLM.from_pretrained(
                model_path,
                torch_dtype=torch.float16,
                device_map="auto"
            )

            self.models['chinese_alpaca'] = model
            self.tokenizers['chinese_alpaca'] = tokenizer

            print(f"✅ Chinese-Alpaca模型加载成功: {model_path}")
            return True
        except Exception as e:
            print(f"❌ Chinese-Alpaca模型加载失败: {e}")
            return False

    def get_model(self, model_name: str):
        """获取已加载的模型"""
        return self.models.get(model_name)

    def get_tokenizer(self, model_name: str):
        """获取已加载的tokenizer"""
        return self.tokenizers.get(model_name)

# 使用示例
if __name__ == "__main__":
    loader = ModelLoader()

    # 加载FinBERT模型
    loader.load_finbert()

    # 获取模型和tokenizer
    model = loader.get_model('finbert')
    tokenizer = loader.get_tokenizer('finbert')
