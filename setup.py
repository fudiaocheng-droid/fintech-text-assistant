from setuptools import setup, find_packages

setup(
    name="fintech-text-assistant",
    version="0.1.0",
    description="基于开源AI模型的金融科技文本处理工具",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/your-username/fintech-text-assistant",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    python_requires=">=3.8",
    install_requires=[
        "transformers>=4.30.0",
        "langchain>=0.0.200",
        "streamlit>=1.24.0",
        "language-tool-python>=2.7.0",
        "torch>=2.0.0",
    ],
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Topic :: Text Processing",
        "Topic :: Office/Business :: Financial",
    ],
    keywords="fintech, text processing, ai, finance, nlp",
    project_urls={
        "Bug Reports": "https://github.com/your-username/fintech-text-assistant/issues",
        "Source": "https://github.com/your-username/fintech-text-assistant",
    },
)
