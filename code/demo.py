#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gradio Demo for Document Summarizer
使用 Gradio 创建文档摘要的 Web 界面
"""

import gradio as gr
import os
import tempfile
from doc_summarizer import DocumentSummarizer


def summarize_file(file_obj, num_points, use_api):
    """
    处理上传的文件并生成摘要
    
    Args:
        file_obj: Gradio 上传的文件对象
        num_points: 摘要要点数量
        use_api: 是否使用 API 模式
    
    Returns:
        str: 格式化的摘要结果
    """
    if file_obj is None:
        return "请先上传一个 .md 文件"
    
    try:
        # 创建临时文件保存上传的内容
        with tempfile.NamedTemporaryFile(mode='wb', suffix='.md', delete=False) as tmp_file:
            content = file_obj.read()
            # 确保内容是 bytes 类型
            if isinstance(content, str):
                content = content.encode('utf-8')
            tmp_file.write(content)
            tmp_file_path = tmp_file.name
        
        try:
            # 创建文档摘要器
            summarizer = DocumentSummarizer(use_api=use_api)
            
            # 生成摘要
            summary = summarizer.summarize_document(tmp_file_path, num_points)
            result = summarizer.format_output(summary)
            
            return result
            
        finally:
            # 清理临时文件
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
                
    except FileNotFoundError as e:
        return f"文件未找到: {str(e)}"
    except PermissionError as e:
        return f"文件权限错误: {str(e)}"
    except UnicodeDecodeError as e:
        return f"文件编码错误: {str(e)}"
    except Exception as e:
        return f"处理文件时出错: {str(e)}"


def create_demo():
    """创建 Gradio 界面"""
    
    with gr.Blocks(
        title="文档摘要工具",
        theme=gr.themes.Soft(),
        css="""
        .gradio-container {
            max-width: 800px !important;
            margin: auto !important;
        }
        .output-box {
            font-family: 'Courier New', monospace !important;
        }
        """
    ) as demo:
        
        gr.Markdown(
            """
            # 📋 文档摘要工具
            
            上传 `.md` 文件，自动生成文档摘要。支持本地 TextRank 算法和 API 调用两种模式。
            
            ---
            """
        )
        
        with gr.Row():
            with gr.Column(scale=1):
                # 文件上传组件
                file_input = gr.File(
                    label="📁 上传 Markdown 文件",
                    file_types=[".md"],
                    file_count="single"
                )
                
                # 参数设置
                with gr.Row():
                    num_points_slider = gr.Slider(
                        minimum=1,
                        maximum=10,
                        value=5,
                        step=1,
                        label="📊 摘要要点数量"
                    )
                
                use_api_checkbox = gr.Checkbox(
                    label="🔗 使用 API 模式（需要配置环境变量）",
                    value=False,
                    info="如需使用 API 模式，请设置 SUMMARIZATION_API_URL 环境变量"
                )
                
                # 生成按钮
                submit_btn = gr.Button(
                    "🚀 生成摘要",
                    variant="primary",
                    size="lg"
                )
                
                # 清除按钮
                clear_btn = gr.Button(
                    "🗑️ 清除",
                    variant="secondary"
                )
            
            with gr.Column(scale=2):
                # 输出结果
                output_text = gr.Textbox(
                    label="📝 摘要结果",
                    lines=15,
                    max_lines=20,
                    show_copy_button=True,
                    elem_classes=["output-box"],
                    placeholder="摘要结果将在这里显示..."
                )
        
        # 示例部分
        gr.Markdown("---")
        gr.Markdown("### 📖 使用说明")
        gr.Markdown(
            """
            1. 点击文件上传区域选择 `.md` 文件，或直接拖拽文件到上传区域
            2. 调整摘要要点数量（默认为 5 个要点）
            3. 可选择使用 API 模式（需要先配置环境变量）
            4. 点击"生成摘要"按钮开始处理
            5. 查看摘要结果，可点击复制按钮复制结果
            """
        )
        
        gr.Markdown("### ⚙️ API 模式配置（可选）")
        gr.Code(
            value="""
# 设置环境变量
export SUMMARIZATION_API_URL="https://your-api-endpoint.com/summarize"
export SUMMARIZATION_API_KEY="your-api-key"
            """.strip(),
            language="bash",
            label="环境变量配置示例"
        )
        
        # 事件绑定
        submit_btn.click(
            fn=summarize_file,
            inputs=[file_input, num_points_slider, use_api_checkbox],
            outputs=output_text,
            show_progress=True
        )
        
        clear_btn.click(
            fn=lambda: (None, 5, False, ""),
            outputs=[file_input, num_points_slider, use_api_checkbox, output_text]
        )
        
        # 文件上传后自动生成摘要（可选）
        file_input.upload(
            fn=summarize_file,
            inputs=[file_input, num_points_slider, use_api_checkbox],
            outputs=output_text,
            show_progress=True
        )
    
    return demo


def main():
    """主函数"""
    print("🚀 启动文档摘要 Gradio Demo...")
    
    # 创建 Demo
    demo = create_demo()
    
    # 启动服务器
    demo.launch(
        server_name="0.0.0.0",  # 允许外部访问
        server_port=7860,       # 默认端口
        share=False,            # 不创建公共链接
        debug=True,             # 启用调试模式
        show_error=True,        # 显示错误信息
        favicon_path=None,      # 使用默认图标
        ssl_verify=False        # 跳过 SSL 验证
    )


if __name__ == "__main__":
    main()