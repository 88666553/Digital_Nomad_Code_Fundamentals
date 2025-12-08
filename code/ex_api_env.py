# 导入 os 模块，用于访问环境变量和操作系统功能
# os 是 Python 标准库的一部分，无需安装，提供了操作系统接口
import os

# 导入 requests 模块，用于发送 HTTP 请求
# requests 是第三方库，需要通过 pip install requests 安装
# 它简化了 HTTP 请求的操作，比 Python 内置的 urllib 更易用
import requests

# 导入 dotenv 模块，用于从 .env 文件中加载环境变量
# python-dotenv 是第三方库，需要通过 pip install python-dotenv 安装
# 它可以自动读取 .env 文件并将变量加载到环境中
from dotenv import load_dotenv

def load_environment():
    """
    加载环境变量
    
    功能说明：
    1. 从 .env 文件中读取配置
    2. 将配置加载到环境变量中
    3. 返回加载结果
    
    Returns:
        bool: 加载成功返回 True，失败返回 False
    """
    try:
        # 调用 load_dotenv() 函数
        # 这个函数会在当前目录及其父目录中查找 .env 文件
        # 如果找到 .env 文件，会将其中的键值对加载到环境变量中
        # load_dotenv() 返回 bool 值表示是否成功加载
        success = load_dotenv()
        
        if success:
            print("✅ 成功加载 .env 文件")
        else:
            print("⚠️  未找到 .env 文件，使用默认配置")
        
        return success
        
    except Exception as e:
        # 捕获可能出现的异常
        # Exception 是所有异常的基类，可以捕获任何类型的异常
        print(f"❌ 加载环境变量时出错: {e}")
        return False

def get_config_from_env():
    """
    从环境变量中获取配置参数
    
    功能说明：
    1. 从环境变量中读取 API 相关配置
    2. 提供默认值作为后备方案
    3. 验证配置的完整性
    
    Returns:
        dict: 包含配置信息的字典
              {
                  'api_key': str,      # API 密钥
                  'base_url': str,      # API 基础地址
                  'default_name': str,  # 默认查询姓名
                  'timeout': int        # 请求超时时间
              }
    """
    # 从环境变量中获取 API 密钥
    # os.getenv() 函数用于获取环境变量的值
    # 参数1: 环境变量名（字符串）
    # 参数2: 默认值（如果环境变量不存在时使用）
    # 返回值: 环境变量的值或默认值
    api_key = os.getenv('API_KEY', 'demo_key')
    
    # 从环境变量中获取 API 基础地址
    # 这里使用 agify.io 的官方地址作为默认值
    base_url = os.getenv('BASE_URL', 'https://api.agify.io')
    
    # 从环境变量中获取默认查询姓名
    # 如果没有设置，默认使用 "michael"
    default_name = os.getenv('DEFAULT_NAME', 'michael')
    
    # 从环境变量中获取超时时间设置
    # 注意：从环境变量读取的是字符串，需要转换为整数
    # int() 函数将字符串转换为整数，如果转换失败会抛出 ValueError
    timeout_str = os.getenv('TIMEOUT', '10')
    
    try:
        # 将超时时间字符串转换为整数
        timeout = int(timeout_str)
    except ValueError:
        # 如果转换失败，使用默认值 10 秒
        print(f"⚠️  超时时间设置无效: {timeout_str}，使用默认值 10 秒")
        timeout = 10
    
    # 构建配置字典并返回
    config = {
        'api_key': api_key,
        'base_url': base_url,
        'default_name': default_name,
        'timeout': timeout
    }
    
    return config

def call_agify_api(name, config):
    """
    调用 agify.io API 进行年龄预测
    
    Args:
        name (str): 要预测年龄的姓名
        config (dict): API 配置信息
        
    Returns:
        dict: API 响应结果，包含预测的年龄信息
              如果请求失败，返回错误信息
    """
    print(f"\n🔍 正在预测姓名 '{name}' 的年龄...")
    print(f"📡 调用 API: {config['base_url']}")
    
    # 构建 API 请求的完整 URL
    # 使用 f-string 格式化字符串，将基础 URL 和参数组合
    # agify.io 的 API 格式：https://api.agify.io/?name=姓名
    url = f"{config['base_url']}?name={name}"
    
    # 构建请求头（Headers）
    # 请求头包含关于请求的元数据信息
    headers = {
        'User-Agent': 'Python API Client',  # 客户端标识
        'Accept': 'application/json',       # 接受 JSON 格式响应
        'API-Key': config['api_key']        # API 密钥（虽然 agify.io 不需要，但作为示例）
    }
    
    try:
        # 发送 HTTP GET 请求
        # requests.get() 函数发送 GET 请求到指定的 URL
        # 参数说明：
        #   url: 请求的目标地址
        #   headers: 请求头字典
        #   timeout: 请求超时时间（秒）
        response = requests.get(url, headers=headers, timeout=config['timeout'])
        
        # 检查 HTTP 响应状态码
        # response.status_code 包含 HTTP 状态码
        # 200 表示请求成功，其他状态码表示不同类型的错误
        # 常见状态码：
        #   200: OK - 请求成功
        #   400: Bad Request - 请求格式错误
        #   401: Unauthorized - 需要认证
        #   404: Not Found - 资源不存在
        #   500: Internal Server Error - 服务器内部错误
        if response.status_code == 200:
            # 请求成功，解析 JSON 响应
            # response.json() 将 JSON 格式的响应体转换为 Python 字典
            # JSON (JavaScript Object Notation) 是一种轻量级的数据交换格式
            # 转换示例：
            #   JSON: {"name": "michael", "age": 42, "count": 12345}
            #   Python Dict: {'name': 'michael', 'age': 42, 'count': 12345}
            data = response.json()
            
            print("✅ API 调用成功！")
            return data
            
        else:
            # 请求失败，显示错误信息
            # response.text 包含响应体的原始文本内容
            print(f"❌ API 调用失败，状态码: {response.status_code}")
            print(f"📄 响应内容: {response.text}")
            
            # 返回错误信息字典
            error_data = {
                'error': True,
                'status_code': response.status_code,
                'message': 'API 请求失败',
                'response': response.text
            }
            return error_data
            
    except requests.exceptions.Timeout:
        # 捕获超时异常
        # requests.exceptions.Timeout 是 requests 库定义的超时异常
        # 当请求超过指定的 timeout 时间时会抛出此异常
        print(f"❌ 请求超时（超过 {config['timeout']} 秒）")
        return {'error': True, 'message': '请求超时'}
        
    except requests.exceptions.ConnectionError:
        # 捕获连接错误
        # requests.exceptions.ConnectionError 当无法连接到服务器时抛出
        # 可能的原因：网络问题、服务器宕机、DNS 解析失败等
        print("❌ 连接错误：无法连接到服务器")
        return {'error': True, 'message': '连接错误'}
        
    except requests.exceptions.RequestException as e:
        # 捕获所有其他 requests 相关的异常
        # RequestException 是所有 requests 异常的基类
        # 作为最后的异常捕获机制，确保程序不会崩溃
        print(f"❌ 请求异常: {e}")
        return {'error': True, 'message': f'请求异常: {e}'}
        
    except Exception as e:
        # 捕获所有其他类型的异常
        # 这是一个兜底的异常处理，确保程序能够继续运行
        print(f"❌ 未知错误: {e}")
        return {'error': True, 'message': f'未知错误: {e}'}

def format_result(name, data):
    """
    格式化并显示 API 响应结果
    
    Args:
        name (str): 查询的姓名
        data (dict): API 响应数据
    """
    print("\n" + "=" * 50)
    print(f"           🎯 年龄预测结果")
    print("=" * 50)
    
    # 检查是否有错误
    # 'error' in data 检查字典中是否存在 'error' 键
    if 'error' in data:
        # 显示错误信息
        print(f"❌ 查询失败: {data.get('message', '未知错误')}")
        if 'status_code' in data:
            print(f"📊 状态码: {data['status_code']}")
        return
    
    # 提取并显示预测结果
    # data.get(key, default) 是安全的字典取值方法
    # 如果键不存在，返回默认值而不是抛出 KeyError 异常
    predicted_name = data.get('name', name)  # API 返回的姓名
    age = data.get('age', 0)                 # 预测的年龄
    count = data.get('count', 0)            # 数据样本数量
    
    print(f"👤 姓名: {predicted_name}")
    print(f"🎂 预测年龄: {age} 岁")
    print(f"📊 数据样本数: {count:,} 人")  # 使用逗号格式化大数字
    
    # 根据年龄给出解释
    if age == 0:
        print(f"💡 提示: '{predicted_name}' 没有足够的数据进行年龄预测")
    elif count < 100:
        print(f"💡 提示: '{predicted_name}' 数据样本较少（{count}人），预测准确性有限")
    else:
        print(f"💡 提示: '{predicted_name}' 基于 {count:,} 个样本的预测较为准确")
    
    print("=" * 50)

def main():
    """
    主函数 - 程序的入口点
    
    功能说明：
    1. 加载环境配置
    2. 获取配置参数
    3. 调用 API 进行预测
    4. 显示结果
    """
    print("🚀 agify.io 年龄预测 API 演示程序")
    print("=" * 50)
    
    # 步骤1: 加载环境变量
    print("📋 步骤 1: 加载配置文件")
    load_environment()
    
    # 步骤2: 获取配置参数
    print("\n📋 步骤 2: 读取配置参数")
    config = get_config_from_env()
    
    # 显示当前配置（隐藏敏感信息）
    print(f"🔑 API 密钥: {'*' * 8}{config['api_key'][-4:] if len(config['api_key']) > 8 else config['api_key']}")
    print(f"🌐 API 地址: {config['base_url']}")
    print(f"👤 默认姓名: {config['default_name']}")
    print(f"⏰ 超时时间: {config['timeout']} 秒")
    
    # 步骤3: 调用 API 进行预测
    print("\n📋 步骤 3: 调用 API 进行预测")
    result = call_agify_api(config['default_name'], config)
    
    # 步骤4: 显示结果
    print("\n📋 步骤 4: 显示预测结果")
    format_result(config['default_name'], result)
    
    # 步骤5: 可选 - 测试其他姓名
    print("\n📋 步骤 5: 测试其他姓名（可选）")
    test_names = ['alice', 'bob', 'charlie', 'david', 'emma']
    
    for test_name in test_names:
        result = call_agify_api(test_name, config)
        format_result(test_name, result)
        
        # 询问是否继续
        # input() 函数等待用户输入
        # .strip() 去除输入字符串前后的空白字符
        # .lower() 将输入转换为小写
        # .startswith() 检查字符串是否以指定字符开头
        continue_test = input("\n❓ 继续测试下一个姓名吗？(y/n): ").strip().lower()
        if not continue_test.startswith('y'):
            print("👋 测试结束，程序退出")
            break
    
    print("\n✨ 感谢使用 agify.io 年龄预测演示程序！")

# Python 程序的标准入口点
# __name__ 是 Python 的内置特殊变量
# 当直接运行此脚本时：__name__ == "__main__"
# 当此脚本被其他模块导入时：__name__ == 模块名（文件名）
# 这种结构使得脚本可以独立运行，也可以作为模块被导入使用
if __name__ == "__main__":
    main()