# 文档摘要工具使用说明

## 安装依赖

```bash
pip install numpy requests
```

## 基本使用

### 1. 使用本地 TextRank 算法（默认）

```bash
python doc_summarizer.py README.md
```

### 2. 使用 API 摘要

```bash
python doc_summarizer.py README.md --api --api-url "your_api_url" --api-key "your_api_key"
```

### 3. 自定义摘要要点数量

```bash
python doc_summarizer.py README.md --num-points 3
```

## 环境变量配置（可选）

可以在 `.env` 文件中配置 API 信息：

```bash
SUMMARIZATION_API_URL=https://your-api-endpoint.com/summarize
SUMMARIZATION_API_KEY=your_api_key_here
```

## 功能特点

1. **双重支持**：支持 API 调用和本地 TextRank 算法
2. **自动降级**：API 失败时自动切换到本地实现
3. **Markdown 处理**：自动清理 Markdown 标记
4. **中文支持**：专门优化中文文本处理
5. **结果保存**：自动保存摘要到文件

## 示例 API 格式

如果您有 API，应该返回如下格式的 JSON：

```json
{
    "summary": [
        "第一个摘要要点",
        "第二个摘要要点",
        "第三个摘要要点"
    ]
}
```

## 代码集成

```python
from doc_summarizer import DocumentSummarizer

# 使用本地实现
summarizer = DocumentSummarizer()
summary = summarizer.summarize_document("README.md", 5)

# 使用 API
summarizer = DocumentSummarizer(use_api=True, api_url="your_url", api_key="your_key")
summary = summarizer.summarize_document("README.md", 5)

# 格式化输出
output = summarizer.format_output(summary)
print(output)
```