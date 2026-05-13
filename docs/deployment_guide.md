# 部署指南

## 环境要求

- Python 3.8+
- 至少 4GB 内存（推荐 8GB+）
- 硬盘空间 5GB+（用于模型文件）

## 本地部署

### 1. 安装

```bash
git clone https://github.com/your-username/fintech-text-assistant.git
cd fintech-text-assistant
pip install -r requirements.txt
```

### 2. 配置

```bash
# 设置必要的环境变量
export OPENAI_API_KEY="your-api-key"
# 或
export HUGGINGFACE_API_KEY="your-api-key"
```

### 3. 运行

```bash
# 开发环境
streamlit run src/ui/app.py

# 生产环境
python -m gunicorn src.ui.app:main -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8501
```

## Docker部署

### 构建镜像

```bash
docker build -t fintech-text-assistant .
```

### 运行容器

```bash
docker run -d -p 8501:8501 \
  -e OPENAI_API_KEY="your-api-key" \
  fintech-text-assistant
```

## 云平台部署

### Streamlit Cloud

1. 将代码推送到GitHub
2. 访问 [share.streamlit.io](https://share.streamlit.io)
3. 连接GitHub仓库
4. 选择 `src/ui/app.py` 作为主文件

### Heroku

```bash
heroku create your-app-name
heroku buildpacks:add heroku/python
git push heroku main
```

## 验证部署

访问部署地址，检查以下内容：

1. Web界面是否正常加载
2. 四大功能模块是否可访问
3. 基础功能是否正常运行

## 故障排查

| 问题 | 解决方案 |
|------|----------|
| 模型加载失败 | 检查网络连接，确保可以访问模型源 |
| 内存不足 | 关闭其他占用内存的程序，或增加可用内存 |
| 依赖安装失败 | 使用 `pip install --no-cache-dir` 重试 |