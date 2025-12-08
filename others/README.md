# Python API 环境变量管理示例

这个项目演示了如何使用环境变量管理 API 配置，并调用外部 API 的完整流程。

## 📁 项目文件结构

```
数字游民python基础/
├── .env                 # 环境变量配置文件（不要提交到版本控制）
├── ex_api_env.py       # 主要的 Python 脚本
├── README.md           # 项目说明文档（本文件）
└── requirements.txt    # Python 依赖包列表
```

## 🚀 快速开始

### 1. 安装依赖包

在终端中运行以下命令安装所需的 Python 包：

```bash
# 安装 requests 库（用于 HTTP 请求）
pip install requests

# 安装 python-dotenv 库（用于读取 .env 文件）
pip install python-dotenv
```

或者一次性安装所有依赖：

```bash
pip install requests python-dotenv
```

### 2. 配置环境变量

项目包含一个示例 `.env` 文件，内容如下：

```env
# API配置示例
API_KEY=your_api_key_here
BASE_URL=https://api.agify.io
DEFAULT_NAME=michael
TIMEOUT=10
```

**重要说明：**
- `.env` 文件包含敏感信息，**不要提交到 Git 版本控制系统**
- 将 `.env` 添加到 `.gitignore` 文件中
- 可以根据需要修改配置参数

### 3. 运行程序

在终端中运行 Python 脚本：

```bash
python ex_api_env.py
```

## 📋 程序功能

### 主要功能
1. **环境变量加载**: 从 `.env` 文件中读取配置
2. **API 调用**: 调用 agify.io API 进行年龄预测
3. **错误处理**: 完善的异常处理机制
4. **结果展示**: 格式化显示预测结果
5. **交互测试**: 支持测试多个姓名

### API 说明
- **API 地址**: https://api.agify.io
- **功能**: 根据姓名预测年龄
- **参数**: `name` - 要预测的姓名
- **返回**: JSON 格式的预测结果

### 示例输出
```
🚀 agify.io 年龄预测 API 演示程序
==================================================
📋 步骤 1: 加载配置文件
✅ 成功加载 .env 文件

📋 步骤 2: 读取配置参数
🔑 API 密钥: ********re
🌐 API 地址: https://api.agify.io
👤 默认姓名: michael
⏰ 超时时间: 10 秒

📋 步骤 3: 调用 API 进行预测
🔍 正在预测姓名 'michael' 的年龄...
📡 调用 API: https://api.agify.io
✅ API 调用成功！

📋 步骤 4: 显示预测结果

==================================================
           🎯 年龄预测结果
==================================================
👤 姓名: michael
🎂 预测年龄: 42 岁
📊 数据样本数: 123,456 人
💡 提示: 'michael' 基于 123,456 个样本的预测较为准确
==================================================
```

## 🔧 代码结构详解

### 1. 环境变量管理
```python
from dotenv import load_dotenv
import os

# 加载 .env 文件
load_dotenv()

# 读取环境变量
api_key = os.getenv('API_KEY', 'default_value')
```

### 2. HTTP 请求
```python
import requests

# 发送 GET 请求
response = requests.get(url, headers=headers, timeout=10)

# 检查响应状态
if response.status_code == 200:
    data = response.json()
```

### 3. 异常处理
```python
try:
    response = requests.get(url, timeout=10)
except requests.exceptions.Timeout:
    print("请求超时")
except requests.exceptions.ConnectionError:
    print("连接错误")
```

## 📚 学习要点

### 环境变量管理
- **为什么使用 .env**: 避免硬编码敏感信息
- **安全性**: 防止 API 密钥泄露
- **灵活性**: 不同环境使用不同配置

### HTTP 请求
- **GET 方法**: 用于获取数据
- **请求头**: 传递元数据信息
- **状态码**: 判断请求是否成功
- **JSON 解析**: 处理 API 响应

### 错误处理
- **网络超时**: 设置合理的超时时间
- **连接错误**: 处理网络问题
- **异常捕获**: 确保程序稳定性

## 🛠️ 自定义配置

### 修改 API 地址
在 `.env` 文件中修改 `BASE_URL`：

```env
BASE_URL=https://your-api-endpoint.com
```

### 添加新的配置项
1. 在 `.env` 文件中添加：
```env
NEW_SETTING=value
```

2. 在 Python 代码中读取：
```python
new_setting = os.getenv('NEW_SETTING', 'default_value')
```

## 🐛 常见问题

### 1. ModuleNotFoundError
**问题**: `ModuleNotFoundError: No module named 'requests'`
**解决**: 运行 `pip install requests`

### 2. .env 文件未找到
**问题**: `⚠️ 未找到 .env 文件`
**解决**: 确保 `.env` 文件在当前目录中

### 3. API 连接失败
**问题**: `❌ 连接错误：无法连接到服务器`
**解决**: 检查网络连接和 API 地址是否正确

### 4. 请求超时
**问题**: `❌ 请求超时`
**解决**: 在 `.env` 文件中增加 `TIMEOUT` 值

## 📈 进阶扩展

### 1. 添加其他 API
```python
def call_other_api(config):
    url = f"{config['OTHER_API_URL']}/endpoint"
    headers = {'Authorization': f"Bearer {config['API_KEY']}"}
    response = requests.get(url, headers=headers)
    return response.json()
```

### 2. 数据持久化
```python
import json

def save_results(data, filename='results.json'):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
```

### 3. 批量处理
```python
def batch_predict(names, config):
    results = []
    for name in names:
        result = call_agify_api(name, config)
        results.append(result)
    return results
```

## 📝 许可证

本项目仅用于学习和演示目的。

## 🤝 贡献

欢迎提交问题和改进建议！

---

**提示**: 这是一个完整的 Python API 调用示例，涵盖了环境变量管理、HTTP 请求、错误处理等核心概念，适合初学者学习和实践。