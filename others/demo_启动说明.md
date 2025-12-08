# 文档摘要 Gradio Demo 启动说明

## 📋 项目简介

这是一个基于 Gradio 的文档摘要 Web 应用，用户可以上传 Markdown 文件，系统会自动生成文档摘要。支持本地 TextRank 算法和外部 API 两种模式。

## 🚀 快速启动

### 1. 环境准备

确保已安装 Python 3.7+：

```bash
python --version
```

### 2. 安装依赖

```bash
# 安装项目依赖
pip install -r requirements.txt
```

### 3. 启动应用

```bash
python demo.py
```

启动成功后会看到类似输出：

```
🚀 启动文档摘要 Gradio Demo...
Running on local URL:  http://0.0.0.0:7860
Running on public URL: https://xxxxxxxx.gradio.live

This share link expires in 72 hours. For free permanent hosting and GPU upgrades, run `gradio deploy` from Terminal.
```

### 4. 访问应用

在浏览器中打开：`http://localhost:7860`

## 📖 使用方法

### 基本使用

1. **上传文件**：点击文件上传区域选择 `.md` 文件，或直接拖拽文件到上传区域
2. **调整参数**：使用滑块调整摘要要点数量（1-10个）
3. **选择模式**：可选择本地模式或 API 模式
4. **生成摘要**：点击"生成摘要"按钮
5. **查看结果**：摘要结果会显示在右侧文本框中，可点击复制按钮复制

### 高级功能

#### API 模式配置（可选）

如果需要使用外部 API 进行摘要，需要先配置环境变量：

**Windows (PowerShell):**
```powershell
$env:SUMMARIZATION_API_URL="https://your-api-endpoint.com/summarize"
$env:SUMMARIZATION_API_KEY="your-api-key"
```

**Windows (CMD):**
```cmd
set SUMMARIZATION_API_URL=https://your-api-endpoint.com/summarize
set SUMMARIZATION_API_KEY=your-api-key
```

**Linux/Mac:**
```bash
export SUMMARIZATION_API_URL="https://your-api-endpoint.com/summarize"
export SUMMARIZATION_API_KEY="your-api-key"
```

配置完成后，在界面中勾选"使用 API 模式"即可。

## ⚙️ 配置选项

### 默认配置

- **服务端口**：7860
- **监听地址**：0.0.0.0（允许外部访问）
- **摘要要点数量**：5个
- **支持文件类型**：仅限 .md 文件

### 自定义配置

如需修改配置，可以编辑 `demo.py` 文件中的 `demo.launch()` 参数：

```python
demo.launch(
    server_name="0.0.0.0",    # 监听地址
    server_port=7860,         # 端口号
    share=False,              # 是否创建公共分享链接
    debug=True,               # 调试模式
    show_error=True           # 显示错误信息
)
```

## 🛠️ 故障排除

### 常见问题

1. **端口被占用**
   ```
   解决方案：修改 server_port 为其他端口（如 7861、8080）
   ```

2. **依赖安装失败**
   ```bash
   # 升级 pip
   python -m pip install --upgrade pip
   
   # 使用清华源安装
   pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/
   ```

3. **文件上传失败**
   - 确保文件格式为 `.md`
   - 检查文件大小是否过大（建议 < 10MB）

4. **API 模式不工作**
   - 检查环境变量是否正确设置
   - 验证 API 端点是否可访问
   - 查看控制台错误信息

### 调试模式

应用默认启用调试模式，可以在控制台查看详细的运行日志和错误信息。

## 📁 项目结构

```
数字游民python基础/
├── demo.py                 # Gradio 主应用
├── doc_summarizer.py       # 文档摘要核心模块
├── requirements.txt        # 项目依赖
├── demo_启动说明.md        # 本说明文件
└── 其他文件...
```

## 🎯 功能特性

- ✅ 支持 Markdown 文件上传
- ✅ 基于 TextRank 的本地摘要算法
- ✅ 支持外部 API 调用（可选）
- ✅ 可调节摘要要点数量
- ✅ 响应式 Web 界面
- ✅ 文件拖拽上传
- ✅ 结果一键复制
- ✅ 实时处理进度显示

## 📝 开发说明

如需二次开发或扩展功能，可以：

1. 修改 `doc_summarizer.py` 添加新的摘要算法
2. 在 `demo.py` 中调整界面布局和交互
3. 扩展支持的文件类型
4. 添加更多参数配置选项

---

**祝您使用愉快！** 🎉