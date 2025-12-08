#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
API 配置示例
展示如何配置和使用 API 摘要功能
"""

import os
from doc_summarizer import DocumentSummarizer, APISummarizer


def example_local_summarization():
    """本地摘要示例"""
    print("=== 本地 TextRank 摘要示例 ===")
    
    summarizer = DocumentSummarizer(use_api=False)
    
    # 摘要单个文件
    summary = summarizer.summarize_document("README.md", 3)
    output = summarizer.format_output(summary)
    print(output)


def example_api_summarization():
    """API 摘要示例"""
    print("=== API 摘要示例 ===")
    
    # 方法1：通过参数传递
    summarizer = DocumentSummarizer(
        use_api=True,
        api_url="https://api.example.com/summarize",
        api_key="your_api_key_here"
    )
    
    # 方法2：通过环境变量（推荐）
    # 在 .env 文件中设置：
    # SUMMARIZATION_API_URL=https://api.example.com/summarize
    # SUMMARIZATION_API_KEY=your_api_key_here
    
    try:
        summary = summarizer.summarize_document("README.md", 5)
        output = summarizer.format_output(summary)
        print(output)
    except Exception as e:
        print(f"API 摘要失败: {e}")


def custom_api_example():
    """自定义 API 示例"""
    print("=== 自定义 API 实现 ===")
    
    class CustomAPISummarizer(APISummarizer):
        def summarize(self, text, num_sentences=5):
            """自定义 API 调用逻辑"""
            # 这里可以实现您的特定 API 调用
            # 例如调用 OpenAI、百度文心一言等
            
            # 示例：伪代码
            headers = {
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            }
            
            data = {
                'model': 'gpt-3.5-turbo',
                'messages': [
                    {'role': 'system', 'content': f'请为以下文本生成{num_sentences}个要点摘要：'},
                    {'role': 'user', 'content': text}
                ],
                'max_tokens': 200
            }
            
            # 实际调用您的 API
            # response = requests.post(self.api_url, json=data, headers=headers)
            # result = response.json()
            # return result['choices'][0]['message']['content'].split('\n')
            
            # 临时返回空结果
            return ["自定义 API 调用示例"]
    
    # 使用自定义 API
    custom_api = CustomAPISummarizer(
        api_url="https://api.openai.com/v1/chat/completions",
        api_key="your_openai_api_key"
    )
    
    summarizer = DocumentSummarizer()
    summarizer.api_summarizer = custom_api
    summarizer.use_api = True


if __name__ == "__main__":
    # 运行本地摘要示例
    example_local_summarization()
    
    print("\n" + "="*50 + "\n")
    
    # 运行 API 摘要示例（需要配置 API）
    # example_api_summarization()
    
    # 自定义 API 示例
    # custom_api_example()