# -*- coding: utf-8 -*-
"""
API 调用教程 - 使用 requests 库调用公共 API 并解析 JSON
功能：调用 agify.io API 预测姓名对应的年龄
"""

# ===== 导入模块 =====
import requests
import json

def call_agify_api(name):
    """
    调用 agify.io API 预测年龄
    
    Args:
        name (str): 要查询的姓名
    
    Returns:
        dict: API 返回的 JSON 数据
    """
    # 构建完整的 API URL
    # f-string 是 Python 3.6+ 的字符串格式化方法，{} 中的变量会被替换为实际值
    api_url = f"https://api.agify.io/?name={name}"
    
    print(f"正在调用 API: {api_url}")
    
    try:
        # 发送 GET 请求到 API
        # requests.get() 函数会向指定 URL 发送 HTTP GET 请求
        response = requests.get(api_url)
        
        # 检查 HTTP 状态码
        # 状态码 200 表示请求成功
        # response.status_code 包含 HTTP 响应状态码
        if response.status_code == 200:
            print("✓ API 调用成功！")
            
            # 解析 JSON 响应数据
            # response.json() 方法将响应内容从 JSON 格式转换为 Python 字典
            # JSON (JavaScript Object Notation) 是一种轻量级数据交换格式
            data = response.json()
            
            # 返回解析后的数据
            return data
        else:
            # 如果状态码不是 200，说明请求失败
            print(f"✗ API 调用失败，状态码: {response.status_code}")
            return None
            
    except requests.exceptions.RequestException as e:
        # 捕获网络请求异常
        # requests.exceptions.RequestException 是所有 requests 异常的基类
        print(f"✗ 网络请求出错: {e}")
        return None

def display_age_prediction(data):
    """
    显示年龄预测结果
    
    Args:
        data (dict): API 返回的数据
    """
    if data is None:
        print("没有数据可显示")
        return
    
    # 从字典中提取数据
    # 字典是 Python 的键值对数据结构，data['key'] 可以获取对应的值
    name = data.get('name')      # .get() 方法比直接用 [] 更安全，如果键不存在会返回 None
    age = data.get('age')        # 获取预测的年龄
    count = data.get('count')    # 获取该名字在数据库中的样本数量
    
    # 打印格式化的结果
    print("\n" + "="*50)
    print("           年龄预测结果")
    print("="*50)
    print(f"姓名: {name}")
    print(f"预测年龄: {age} 岁")
    print(f"数据样本数: {count}")
    print("="*50)
    
    # 额外的解释说明
    if age is not None:
        if count > 1000:
            print(f"💡 提示: '{name}' 是一个常见名字，基于 {count} 个样本的预测较为准确")
        else:
            print(f"💡 提示: '{name}' 是一个较少见名字，仅基于 {count} 个样本的预测")
    else:
        print("💡 提示: 无法预测该名字的年龄，可能是名字太罕见")

def main():
    """
    主函数 - 程序的入口点
    """
    print("🌟 Agify.io 年龄预测 API 调用演示")
    print("="*50)
    
    # 要查询的姓名列表
    names_to_check = ["michael", "john", "mary", "张三", "test123"]
    
    # 遍历每个姓名进行查询
    for name in names_to_check:
        print(f"\n🔍 查询姓名: {name}")
        
        # 调用 API 获取预测数据
        result = call_agify_api(name)
        
        # 显示结果
        display_age_prediction(result)
        
        # 添加分隔线，方便查看不同姓名的结果
        if name != names_to_check[-1]:  # 最后一个姓名不加分隔线
            print("-" * 50)

# ===== 程序入口点 =====
# 这是一个 Python 的标准用法
# __name__ 是 Python 的内置变量，当直接运行此脚本时，__name__ 的值为 "__main__"
# 当被其他模块导入时，__name__ 的值为模块名
# 这样可以确保 main() 函数只在直接运行脚本时执行，而不会在被导入时执行
if __name__ == "__main__":
    main()