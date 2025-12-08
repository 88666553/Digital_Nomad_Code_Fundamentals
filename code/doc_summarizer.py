#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文档摘要工具
支持两种模式：
1. API 调用获取摘要
2. 基于 TextRank 的本地摘要（fallback）
"""

import os
import re
import argparse
import requests
import numpy as np
from typing import List, Tuple, Optional
from collections import defaultdict
import math


class TextRankSummarizer:
    """基于 TextRank 算法的文本摘要器"""
    
    def __init__(self, damping: float = 0.85, max_iter: int = 100, tolerance: float = 1e-5):
        self.damping = damping
        self.max_iter = max_iter
        self.tolerance = tolerance
        
    def sentence_similarity(self, sent1: str, sent2: str) -> float:
        """计算两个句子之间的相似度"""
        words1 = set(sent1.lower().split())
        words2 = set(sent2.lower().split())
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1 & words2
        union = words1 | words2
        
        # 使用 Jaccard 相似度，更稳定
        return len(intersection) / len(union) if union else 0.0
    
    def build_similarity_matrix(self, sentences: List[str]) -> np.ndarray:
        """构建句子相似度矩阵"""
        n = len(sentences)
        similarity_matrix = np.zeros((n, n))
        
        # 只计算上三角矩阵，然后复制到下三角（优化性能）
        for i in range(n):
            for j in range(i + 1, n):
                similarity = self.sentence_similarity(sentences[i], sentences[j])
                similarity_matrix[i][j] = similarity
                similarity_matrix[j][i] = similarity  # 对称矩阵
        
        # 归一化矩阵
        row_sums = np.sum(similarity_matrix, axis=1, keepdims=True)
        # 避免除零错误
        row_sums[row_sums == 0] = 1
        similarity_matrix = similarity_matrix / row_sums
        
        return similarity_matrix
    
    def textrank(self, similarity_matrix: np.ndarray) -> List[float]:
        """TextRank 算法"""
        n = len(similarity_matrix)
        scores = np.ones(n) / n
        
        for _ in range(self.max_iter):
            new_scores = np.zeros(n)
            
            for i in range(n):
                for j in range(n):
                    new_scores[i] += similarity_matrix[j][i] * scores[j]
                
                new_scores[i] = (1 - self.damping) + self.damping * new_scores[i]
            
            # 检查收敛
            if np.sum(np.abs(new_scores - scores)) < self.tolerance:
                break
            
            scores = new_scores
        
        return scores.tolist()
    
    def summarize(self, text: str, num_sentences: int = 5) -> List[str]:
        """生成摘要"""
        # 分句
        sentences = re.split(r'[.!?。！？]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if len(sentences) <= num_sentences:
            return sentences
        
        # 计算相似度矩阵
        similarity_matrix = self.build_similarity_matrix(sentences)
        
        # 运行 TextRank
        scores = self.textrank(similarity_matrix)
        
        # 获取 top-k 句子
        sentence_scores = list(zip(sentences, scores))
        sentence_scores.sort(key=lambda x: x[1], reverse=True)
        
        top_sentences = [sent for sent, _ in sentence_scores[:num_sentences]]
        
        # 按原文顺序返回
        original_order = []
        for sent in sentences:
            if sent in top_sentences:
                original_order.append(sent)
                if len(original_order) == num_sentences:
                    break
        
        return original_order


class APISummarizer:
    """API 调用摘要器"""
    
    def __init__(self, api_url: str = None, api_key: str = None):
        self.api_url = api_url or os.getenv('SUMMARIZATION_API_URL')
        self.api_key = api_key or os.getenv('SUMMARIZATION_API_KEY')
    
    def summarize(self, text: str, num_sentences: int = 5) -> List[str]:
        """调用 API 获取摘要"""
        if not self.api_url:
            raise ValueError("未配置 API URL")
        
        # 输入验证
        if not text or not text.strip():
            raise ValueError("文本内容不能为空")
        
        if num_sentences < 1 or num_sentences > 20:
            raise ValueError("摘要句子数量必须在 1-20 之间")
        
        headers = {
            'Content-Type': 'application/json'
        }
        
        # 只有在 API Key 存在时才添加 Authorization 头
        if self.api_key:
            headers['Authorization'] = f'Bearer {self.api_key}'
        
        data = {
            'text': text.strip(),
            'max_sentences': min(num_sentences, 20),  # 限制最大值
            'language': 'zh'
        }
        
        try:
            response = requests.post(self.api_url, json=data, headers=headers, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            
            # 验证响应格式
            if not isinstance(result, dict):
                raise ValueError("API 响应格式错误")
            
            summary = result.get('summary', [])
            
            if not isinstance(summary, list):
                raise ValueError("API 返回的摘要格式错误")
            
            return summary
            
        except requests.exceptions.Timeout:
            raise requests.RequestException("API 请求超时")
        except requests.exceptions.ConnectionError:
            raise requests.RequestException("无法连接到 API 服务器")
        except requests.exceptions.HTTPError as e:
            raise requests.RequestException(f"HTTP 错误: {e.response.status_code}")
        except requests.RequestException as e:
            print(f"API 调用失败: {e}")
            raise


class DocumentSummarizer:
    """文档摘要主类"""
    
    def __init__(self, use_api: bool = False, api_url: str = None, api_key: str = None):
        self.use_api = use_api
        self.api_summarizer = APISummarizer(api_url, api_key) if use_api else None
        self.local_summarizer = TextRankSummarizer()
    
    def read_markdown_file(self, file_path: str) -> str:
        """读取 Markdown 文件"""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 移除 Markdown 标记
        # 移除代码块
        content = re.sub(r'```[\s\S]*?```', '', content)
        # 移除行内代码
        content = re.sub(r'`[^`]*`', '', content)
        # 移除标题标记
        content = re.sub(r'^#{1,6}\s*', '', content, flags=re.MULTILINE)
        # 移除链接
        content = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', content)
        # 移除图片
        content = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', content)
        # 移除列表标记
        content = re.sub(r'^[-*+]\s*', '', content, flags=re.MULTILINE)
        content = re.sub(r'^\d+\.\s*', '', content, flags=re.MULTILINE)
        # 移除引用标记
        content = re.sub(r'^>\s*', '', content, flags=re.MULTILINE)
        # 移除粗体和斜体
        content = re.sub(r'\*\*([^*]*)\*\*', r'\1', content)
        content = re.sub(r'\*([^*]*)\*', r'\1', content)
        content = re.sub(r'__([^_]*)__', r'\1', content)
        content = re.sub(r'_([^_]*)_', r'\1', content)
        
        return content.strip()
    
    def summarize_document(self, file_path: str, num_points: int = 5) -> List[str]:
        """生成文档摘要"""
        print(f"正在读取文件: {file_path}")
        
        # 读取并清理文本
        text = self.read_markdown_file(file_path)
        
        if not text:
            return ["文档内容为空"]
        
        print(f"文档长度: {len(text)} 字符")
        
        # 尝试使用 API 摘要
        if self.use_api and self.api_summarizer:
            try:
                print("正在使用 API 生成摘要...")
                summary = self.api_summarizer.summarize(text, num_points)
                return summary
            except Exception as e:
                print(f"API 摘要失败，切换到本地实现: {e}")
        
        # 使用本地 TextRank 实现
        print("正在使用本地 TextRank 算法生成摘要...")
        summary = self.local_summarizer.summarize(text, num_points)
        return summary
    
    def format_output(self, summary: List[str]) -> str:
        """格式化输出"""
        if not summary:
            return "无法生成摘要"
        
        output = f"📋 文档摘要 (Top-{len(summary)} 要点):\n"
        output += "=" * 50 + "\n\n"
        
        for i, point in enumerate(summary, 1):
            output += f"{i}. {point}\n"
        
        return output


def main():
    parser = argparse.ArgumentParser(description='文档摘要工具')
    parser.add_argument('file_path', help='Markdown 文件路径')
    parser.add_argument('--api', action='store_true', help='使用 API 摘要（默认使用本地实现）')
    parser.add_argument('--num-points', type=int, default=5, help='摘要要点数量 (默认: 5)')
    parser.add_argument('--api-url', help='API URL')
    parser.add_argument('--api-key', help='API Key')
    
    args = parser.parse_args()
    
    try:
        summarizer = DocumentSummarizer(
            use_api=args.api,
            api_url=args.api_url,
            api_key=args.api_key
        )
        
        summary = summarizer.summarize_document(args.file_path, args.num_points)
        output = summarizer.format_output(summary)
        
        print(output)
        
        # 可选：保存摘要到文件
        output_file = args.file_path.replace('.md', '_summary.txt')
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(output)
        print(f"\n摘要已保存到: {output_file}")
        
    except Exception as e:
        print(f"错误: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())