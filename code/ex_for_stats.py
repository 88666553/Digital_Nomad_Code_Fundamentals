# 导入操作系统相关功能的模块，用于文件路径操作、文件存在性检查、文件信息获取等
import os
# 导入时间处理模块，用于获取当前时间、计算时间差等时间相关操作
import time
# 导入日期时间模块，用于处理日期和时间的计算和格式化
from datetime import datetime, timedelta

def count_py_lines(path, days=7):
    """
    统计指定目录下指定天数内被修改的.py文件的行数
    
    Args:
        path (str): 要统计的目录路径
        days (int): 统计最近多少天内的文件，默认为7天
        
    Returns:
        dict: 包含统计结果的字典，格式为:
            {
                'total_lines': int,      # 总行数
                'file_count': int,       # 文件数量
                'files': list,           # 文件信息列表
                'path': str,             # 统计路径
                'days': int              # 统计天数
            }
    
    功能说明：
    1. 遍历指定目录下的所有文件
    2. 筛选出.py文件且在指定天数内被修改过
    3. 统计这些文件的总行数和详细信息
    4. 返回结构化的统计结果
    """
    # 验证路径是否存在
    if not os.path.exists(path):
        raise FileNotFoundError(f"路径不存在: {path}")
    
    # 验证路径是否为目录
    if not os.path.isdir(path):
        raise NotADirectoryError(f"路径不是目录: {path}")
    
    # 获取当前时间的时间戳（秒数）
    # time.time() 返回从1970年1月1日00:00:00 UTC开始的秒数
    current_timestamp = time.time()
    
    # 计算指定天数前的秒数（天数 * 24小时 * 60分钟 * 60秒）
    # 这是指定天数前的时间戳，用于判断文件是否在最近指定天数内被修改
    target_days_ago = current_timestamp - (days * 24 * 60 * 60)
    
    # 初始化统计变量
    total_lines = 0        # 存储所有符合条件的文件的总行数
    file_count = 0         # 存储符合条件的文件数量
    matched_files = []     # 存储符合条件的文件详细信息列表
    
    # os.listdir(path) 返回指定目录下的所有文件和文件夹名称的列表
    # for 循环遍历列表中的每一个文件名
    for filename in os.listdir(path):
        # 检查文件名是否以 '.py' 结尾（字符串的 endswith() 方法）
        if filename.endswith('.py'):
            # 构建文件的完整路径
            # os.path.join() 是跨平台的路径连接方法，自动处理不同操作系统的路径分隔符
            file_path = os.path.join(path, filename)
            
            # 确保是文件而不是目录
            if os.path.isfile(file_path):
                # 获取文件的最后修改时间的时间戳
                # os.path.getmtime() 返回文件最后修改时间的时间戳
                file_modified_time = os.path.getmtime(file_path)
                
                # 判断文件是否在指定天数内被修改过
                # 比较：文件修改时间 > 指定天数前的时间戳
                if file_modified_time > target_days_ago:
                    try:
                        # 尝试打开文件并统计行数
                        # 'r' 表示以只读模式打开文件
                        # encoding='utf-8' 指定使用UTF-8编码，支持中文字符
                        # with 语句确保文件操作完成后自动关闭文件，避免资源泄漏
                        with open(file_path, 'r', encoding='utf-8') as file:
                            # 读取文件的所有行，返回一个包含所有行的列表
                            lines = file.readlines()
                            # len(lines) 获取列表长度，即文件的行数
                            line_count = len(lines)
                            
                            # 累加总行数
                            total_lines += line_count
                            # 文件计数加1
                            file_count += 1
                            
                            # 格式化文件的修改时间为可读格式
                            # datetime.fromtimestamp() 将时间戳转换为datetime对象
                            # strftime() 将datetime对象格式化为字符串
                            modified_time_str = datetime.fromtimestamp(file_modified_time).strftime('%Y-%m-%d %H:%M:%S')
                            
                            # 创建文件详细信息字典
                            file_info = {
                                'name': filename,
                                'path': file_path,
                                'lines': line_count,
                                'modified_time': modified_time_str,
                                'modified_timestamp': file_modified_time
                            }
                            
                            # 将文件信息添加到列表中
                            matched_files.append(file_info)
                            
                    except Exception as e:
                        # 捕获并处理可能出现的异常（如文件编码问题、权限问题等）
                        # Exception 是所有异常的基类，e 是异常对象
                        # 创建错误信息文件记录，但仍继续处理其他文件
                        file_error_info = {
                            'name': filename,
                            'path': file_path,
                            'error': str(e),
                            'lines': 0,
                            'modified_time': 'Unknown',
                            'modified_timestamp': 0
                        }
                        matched_files.append(file_error_info)
    
    # 构建并返回结果字典
    result = {
        'total_lines': total_lines,
        'file_count': file_count,
        'files': matched_files,
        'path': path,
        'days': days
    }
    
    # 返回统计结果
    return result

def count_lines_in_python_files():
    """
    统计当前目录下最近7天被修改的.py文件的行数（保持向后兼容）
    
    这是原始函数的包装器，调用新的 count_py_lines 函数并打印结果
    
    Returns:
        int: 符合条件的.py文件总行数
    """
    # 获取当前脚本所在的文件夹路径
    current_folder = os.path.dirname(os.path.abspath(__file__))
    
    # 调用新的统计函数
    result = count_py_lines(current_folder, days=7)
    
    # 打印详细信息（保持原有输出格式）
    print("🔍 统计最近7天内修改的Python文件行数")
    print("=" * 50)
    
    # 遍历文件列表并打印详细信息
    for file_info in result['files']:
        if 'error' in file_info:
            # 处理出错的文件
            print(f"❌ 处理文件 {file_info['name']} 时出错: {file_info['error']}")
        else:
            # 处理正常的文件
            print(f"📄 {file_info['name']}")
            print(f"   行数: {file_info['lines']} 行")
            print(f"   修改时间: {file_info['modified_time']}")
            print("-" * 30)
    
    # 打印统计结果
    print("=" * 50)
    print(f"📊 统计结果:")
    print(f"   符合条件的文件数量: {result['file_count']} 个")
    print(f"   总行数: {result['total_lines']} 行")
    
    # 如果有符合条件的文件，打印文件列表
    if result['files']:
        print(f"\n📋 文件列表:")
        for file_info in result['files']:
            if 'error' not in file_info:
                print(f"   • {file_info['name']} ({file_info['lines']}行)")
    
    # 返回总行数
    return result['total_lines']

def main():
    """
    主函数 - 程序的入口点
    
    负责调用统计函数并处理程序的整体流程
    """
    # 调用统计函数并获取结果
    total_lines = count_lines_in_python_files()
    
    # 打印程序结束信息
    print(f"\n✅ 统计完成！总计 {total_lines} 行代码")

# Python程序的标准入口点
# __name__ 是Python的内置变量
# 当直接运行此脚本时，__name__ 的值为 "__main__"
# 当此脚本被其他模块导入时，__name__ 的值为模块名（不包含.py后缀）
# 这种结构确保只有直接运行脚本时才会执行main()函数
if __name__ == "__main__":
    main()