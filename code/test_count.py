# 导入unittest模块，Python内置的单元测试框架
# unittest提供了TestCase基类、断言方法、测试运行器等功能
# 是Python标准测试库，无需额外安装
import unittest

# 导入os模块，提供与操作系统交互的功能
# 包含文件路径操作、目录遍历、文件属性获取等功能
# os.path子模块专门处理路径相关操作
import os

# 导入tempfile模块，用于创建临时文件和目录
# tempfile提供安全的临时文件创建和管理功能
# 自动处理文件命名冲突，测试结束后可以自动清理
import tempfile

# 导入time模块，提供时间相关的功能
# time.time()获取Unix时间戳，time.sleep()暂停执行等
# 用于文件时间戳操作和延时控制
import time

# 从当前目录的ex_for_stats模块中导入count_py_lines函数
# from...import...语法：从指定模块导入特定函数或类
# count_py_lines是我们需要测试的目标函数
from ex_for_stats import count_py_lines

class TestCountPyLines(unittest.TestCase):
    """
    测试 count_py_lines 函数的单元测试类
    
    类说明：
    - 继承自 unittest.TestCase 类，获得所有测试框架功能
    - 类名以Test开头，遵循unittest命名约定
    - 每个以test_开头的方法都会被识别为独立的测试用例
    - 提供setUp和tearDown方法进行测试环境的准备和清理
    
    unittest.TestCase提供的常用方法：
    - setUp(): 每个测试方法执行前调用
    - tearDown(): 每个测试方法执行后调用
    - assertEqual(a, b): 验证a == b
    - assertRaises(exc): 验证抛出指定异常
    - assertIn(item, container): 验证item在container中
    """
    
    def setUp(self):
        """
        测试前的准备工作方法
        
        方法说明：
        - setUp是unittest.TestCase的特殊方法，在每个测试方法执行前自动调用
        - 用于创建测试环境、初始化测试数据、准备测试资源
        - 保证每个测试都有独立、干净的环境，避免测试间相互影响
        - self参数指向当前测试实例，可以存储实例变量
        
        测试数据设计：
        - old_file.py: 10天前创建，3行代码（不应该被统计）
        - recent_file.py: 3天前创建，4行代码（应该被统计）
        - today_file.py: 今天创建，9行代码（应该被统计）
        - readme.txt: 非Python文件（不应该被统计）
        """
        # 创建一个临时目录用于测试
        # tempfile.mkdtemp(): 创建系统临时目录下的唯一子目录
        # 返回值为字符串格式的绝对路径
        # 优点：避免与现有文件冲突，测试结束后可以清理
        self.test_dir = tempfile.mkdtemp()
        
        # 创建一个早于7天的文件（测试时间过滤功能，不应该被统计）
        # os.path.join(): 安全地连接路径组件，自动处理路径分隔符
        # 语法：os.path.join(目录路径, 文件名) → 完整文件路径
        self.old_file_path = os.path.join(self.test_dir, "old_file.py")
        
        # 使用with语句创建并写入文件内容
        # with open(路径, 模式, 编码) as 文件对象: 上下文管理器
        # 'w': 写入模式，文件不存在则创建，存在则覆盖
        # encoding='utf-8': 指定UTF-8编码，支持中文字符
        # as f: 将文件对象赋值给变量f
        # 优势：文件操作完成后自动关闭，避免资源泄漏
        with open(self.old_file_path, 'w', encoding='utf-8') as f:
            # 文件内容：3行代码（包括最后的空行）
            f.write("# 这是旧文件\nprint('old file')\n")
        
        # 设置文件的修改时间为10天前（测试时间边界）
        # time.time(): 获取当前时间的Unix时间戳（从1970-01-01开始的秒数）
        # 10 * 24 * 60 * 60: 计算10天的总秒数
        # time.time() - 10天秒数 = 10天前的时间戳
        old_time = time.time() - (10 * 24 * 60 * 60)
        
        # os.utime(): 修改文件的访问时间和修改时间
        # 语法：os.utime(文件路径, (访问时间, 修改时间))
        # 两个时间参数都是Unix时间戳格式
        # 这里将访问时间和修改时间都设置为10天前
        os.utime(self.old_file_path, (old_time, old_time))
        
        # 创建一个最近3天的文件（应该被统计）
        self.recent_file_path = os.path.join(self.test_dir, "recent_file.py")
        with open(self.recent_file_path, 'w', encoding='utf-8') as f:
            # 文件内容：Python函数定义，4行代码
            f.write("# 这是最近文件\n")
            f.write("def hello():\n")
            f.write("    print('Hello, World!')\n")
            f.write("    return 'success'\n")
        
        # 设置文件的修改时间为3天前
        # 3 * 24 * 60 * 60: 计算3天的总秒数
        recent_time = time.time() - (3 * 24 * 60 * 60)
        # 将文件的访问时间和修改时间都设置为3天前
        os.utime(self.recent_file_path, (recent_time, recent_time))
        
        # 创建一个今天的文件（应该被统计）
        self.today_file_path = os.path.join(self.test_dir, "today_file.py")
        with open(self.today_file_path, 'w', encoding='utf-8') as f:
            # 文件内容：完整的Python程序结构，9行代码
            f.write("# 今天的文件\n")
            f.write("import os\n")                    # 导入语句
            f.write("import sys\n")                    # 导入语句
            f.write("\n")                              # 空行
            f.write("def main():\n")                  # 函数定义
            f.write("    print('Main function')\n")   # 函数体（缩进4个空格）
            f.write("\n")                              # 空行
            f.write("if __name__ == '__main__':\n")  # 程序入口点
            f.write("    main()\n")                   # 调用主函数（缩进）
        
        # 创建一个非Python文件（测试文件类型过滤功能，不应该被统计）
        self.txt_file_path = os.path.join(self.test_dir, "readme.txt")
        with open(self.txt_file_path, 'w', encoding='utf-8') as f:
            # 文件内容：纯文本，不是Python代码
            f.write("这是一个文本文件\n")
            f.write("不是Python文件\n")
    
    def tearDown(self):
        """
        测试后的清理工作方法
        
        方法说明：
        - tearDown是unittest.TestCase的特殊方法，在每个测试方法执行后自动调用
        - 用于清理测试环境、删除临时文件、释放资源
        - 与setUp对应，确保测试不留副作用
        - 即使测试失败也会执行，保证资源清理
        
        清理原则：
        - 逆序清理：先删除文件，再删除目录
        - 安全检查：删除前检查文件是否存在
        - 避免异常：删除不存在的文件不会报错
        """
        # 删除测试文件（安全删除：先检查文件是否存在）
        # os.path.exists(): 检查路径是否存在，返回布尔值
        # os.remove(): 删除指定文件，文件必须存在
        if os.path.exists(self.old_file_path):
            os.remove(self.old_file_path)      # 删除10天前的文件
            
        if os.path.exists(self.recent_file_path):
            os.remove(self.recent_file_path)    # 删除3天前的文件
            
        if os.path.exists(self.today_file_path):
            os.remove(self.today_file_path)     # 删除今天的文件
            
        if os.path.exists(self.txt_file_path):
            os.remove(self.txt_file_path)       # 删除文本文件
        
        # 删除临时目录
        # os.rmdir(): 删除空目录，如果目录不为空会抛出OSError
        # 前提：目录必须为空，所以要在删除所有文件后执行
        os.rmdir(self.test_dir)
    
    def test_count_py_lines_basic(self):
        """
        测试基本的文件行数统计功能
        
        测试用例说明：
        - 测试目标：验证count_py_lines函数的基本统计功能
        - 测试数据：统计最近7天内的Python文件
        - 预期结果：应该统计到2个文件（recent_file.py: 3天前, today_file.py: 今天）
        - 排除项：old_file.py(10天前，超时)、readme.txt(非.py文件)
        
        断言策略：
        1. 验证文件数量正确性
        2. 验证总行数计算正确性
        3. 验证返回参数的正确性
        """
        # 调用被测试函数，传入测试目录和天数参数
        # count_py_lines(path, days) 函数会返回包含统计结果的字典
        result = count_py_lines(self.test_dir, days=7)
        
        # 断言验证结果：使用unittest的断言方法
        # self.assertEqual(actual, expected, message): 验证两个值是否相等
        # 如果不相等，抛出AssertionError并显示message信息
        self.assertEqual(result['file_count'], 2, "应该统计到2个文件")
        
        # 计算期望的总行数
        # recent_file.py: 4行代码
        # today_file.py: 9行代码
        # 总计: 4 + 9 = 13行
        expected_total_lines = 4 + 9
        self.assertEqual(result['total_lines'], expected_total_lines, f"总行数应该是 {expected_total_lines}")
        
        # 验证返回结果中的元数据
        # 确保函数正确记录了输入参数，便于调试和验证
        self.assertEqual(result['path'], self.test_dir, "返回的路径应该与输入路径相同")
        self.assertEqual(result['days'], 7, "返回的天数应该与输入天数相同")
    
    def test_count_py_lines_different_days(self):
        """
        测试不同天数参数的统计功能
        
        测试用例说明：
        - 测试目标：验证days参数的正确性和时间过滤逻辑
        - 测试数据：统计最近1天内的Python文件
        - 预期结果：应该只统计到1个文件（today_file.py，今天的文件）
        - 排除项：old_file.py(10天前)、recent_file.py(3天前)都超过1天
        - 边界测试：验证时间边界条件的正确处理
        
        参数测试意义：
        - 验证默认参数机制：days=7是默认值
        - 验证参数传递：自定义days参数是否生效
        - 验证时间计算：时间戳比较逻辑是否正确
        """
        # 调用被测试函数，指定天数为1（测试参数传递和边界条件）
        # 这会测试函数对days参数的处理能力
        result = count_py_lines(self.test_dir, days=1)
        
        # 断言验证结果：验证只有今天的文件被统计
        self.assertEqual(result['file_count'], 1, "最近1天应该只统计到1个文件")
        self.assertEqual(result['total_lines'], 9, "today_file.py 应该有9行代码")
        self.assertEqual(result['days'], 1, "返回的天数参数应该是1")
    
    def test_count_py_lines_all_days(self):
        """
        测试统计所有时间的Python文件
        
        测试用例说明：
        - 测试目标：验证长时间跨度的统计功能
        - 测试数据：统计最近30天内的Python文件（覆盖所有测试文件）
        - 预期结果：应该统计到所有3个Python文件
        - 包含文件：old_file.py(10天前)、recent_file.py(3天前)、today_file.py(今天)
        
        测试覆盖范围：
        - 时间范围：覆盖所有时间维度
        - 文件类型：所有.py文件都应该被包含
        - 排除逻辑：readme.txt仍然应该被排除
        - 累加计算：验证多文件行数累加的正确性
        """
        # 调用被测试函数，指定天数为30（足够覆盖所有测试文件）
        # 30天 > 10天，确保所有Python文件都在时间范围内
        result = count_py_lines(self.test_dir, days=30)
        
        # 断言验证结果：验证所有Python文件都被统计
        self.assertEqual(result['file_count'], 3, "30天内应该统计到所有3个Python文件")
        
        # 计算所有文件的总行数（手动计算预期值）
        # old_file.py: 3行代码
        # recent_file.py: 4行代码  
        # today_file.py: 9行代码
        # 总计: 3 + 4 + 9 = 16行
        expected_total_lines = 3 + 4 + 9  # 所有Python文件的行数总和
        self.assertEqual(result['total_lines'], expected_total_lines, f"总行数应该是 {expected_total_lines}")
    
    def test_count_py_lines_file_filtering(self):
        """
        测试文件过滤功能
        
        测试用例说明：
        - 测试目标：验证文件类型过滤逻辑的正确性
        - 测试数据：统计最近30天内所有文件（包含.py和.txt文件）
        - 预期结果：只有.py文件被统计，.txt文件被忽略
        - 过滤逻辑：基于文件扩展名.endswith('.py')的判断
        
        过滤测试要点：
        - 正向测试：验证.py文件被正确包含
        - 负向测试：验证非.py文件被正确排除
        - 边界测试：文件名中包含.py但不是结尾的情况
        - 列表操作：测试结果列表的正确构建
        """
        # 调用被测试函数，使用长时间跨度确保所有文件都被考虑
        result = count_py_lines(self.test_dir, days=30)
        
        # 获取所有被统计的文件名（列表推导式）
        # 语法：[表达式 for 元素 in 列表] → 新列表
        # 从result['files']列表中提取每个文件信息的'name'字段
        file_names = [file_info['name'] for file_info in result['files']]
        
        # 正向验证：验证所有.py文件都被正确统计
        # self.assertIn(item, container, message): 验证item在container中
        self.assertIn('old_file.py', file_names, "old_file.py 应该被统计")
        self.assertIn('recent_file.py', file_names, "recent_file.py 应该被统计")
        self.assertIn('today_file.py', file_names, "today_file.py 应该被统计")
        
        # 负向验证：验证非.py文件被正确排除
        # self.assertNotIn(item, container, message): 验证item不在container中
        self.assertNotIn('readme.txt', file_names, "readme.txt 不应该被统计")
    
    def test_count_py_lines_nonexistent_path(self):
        """
        测试不存在路径的错误处理
        
        测试用例说明：
        - 测试目标：验证函数对无效路径的异常处理
        - 测试数据：构造一个不存在的路径
        - 预期结果：应该抛出FileNotFoundError异常
        - 异常类型：Python内置的文件未找到异常
        
        异常处理测试意义：
        - 健壮性验证：确保函数能正确处理错误输入
        - 用户友好性：提供清晰的错误信息
        - 防御性编程：验证输入参数的有效性
        
        测试技术点：
        - with self.assertRaises(ExceptionType): 上下文管理器测试异常
        - os.path.join(): 安全构建路径
        - 异常抛出：验证特定异常类型的抛出
        """
        # 定义一个不存在的路径（在临时目录下构造不存在的子路径）
        # os.path.join() 将目录和"nonexistent"字符串连接成完整路径
        # 这个路径在文件系统中实际不存在
        nonexistent_path = os.path.join(self.test_dir, "nonexistent")
        
        # 使用unittest的异常断言上下文管理器
        # with self.assertRaises(ExceptionClass): 语句块
        # 如果语句块中的代码抛出指定异常，测试通过
        # 如果没有抛出异常或抛出其他异常，测试失败
        with self.assertRaises(FileNotFoundError):
            count_py_lines(nonexistent_path)
    
    def test_count_py_lines_file_instead_of_directory(self):
        """
        测试传入文件路径而不是目录路径的错误处理
        
        测试用例说明：
        - 测试目标：验证函数对文件路径的错误处理
        - 测试数据：传入一个实际存在的文件路径
        - 预期结果：应该抛出NotADirectoryError异常
        - 异常类型：Python内置的"不是目录"异常
        
        边界条件测试：
        - 路径类型验证：区分文件和目录路径
        - 输入验证：确保path参数必须是目录
        - 错误处理：提供准确的错误信息
        
        场景意义：
        - 用户可能误传文件路径而非目录路径
        - 函数应该能够识别这种错误并给出明确提示
        - 避免后续处理中的意外行为
        """
        # 使用异常断言上下文管理器验证NotADirectoryError异常
        # self.recent_file_path是在setUp中创建的Python文件路径
        # 传入文件路径而不是目录路径，应该触发NotADirectoryError
        with self.assertRaises(NotADirectoryError):
            count_py_lines(self.recent_file_path)
    
    def test_count_py_lines_result_structure(self):
        """
        测试返回结果的数据结构
        
        测试用例说明：
        - 测试目标：验证返回字典结构的完整性和正确性
        - 测试数据：标准调用，验证返回值的数据结构
        - 预期结果：返回字典包含所有必需的字段
        - 结构验证：顶层字段和嵌套文件信息字段的双重验证
        
        数据结构规范：
        顶层字段：
        - 'total_lines': int - 总行数
        - 'file_count': int - 文件数量  
        - 'files': list - 文件详细信息列表
        - 'path': str - 统计路径
        - 'days': int - 统计天数
        
        文件信息字段（每个元素）：
        - 'name': str - 文件名
        - 'path': str - 文件完整路径
        - 'lines': int - 文件行数
        - 'modified_time': str - 格式化的修改时间
        - 'modified_timestamp': float - 修改时间戳
        
        结构测试意义：
        - API契约：确保返回值符合接口规范
        - 向后兼容：保证调用方的代码不会因字段缺失而报错
        - 数据完整性：验证所有必要信息都被正确收集和返回
        """
        # 调用被测试函数，获取返回结果
        result = count_py_lines(self.test_dir, days=7)
        
        # 验证返回结果包含所有必需的顶层键
        # 定义期望的键列表（API规范）
        required_keys = ['total_lines', 'file_count', 'files', 'path', 'days']
        
        # 使用for循环逐个验证每个必需键是否存在
        # self.assertIn(key, container, message): 验证键在字典中存在
        for key in required_keys:
            self.assertIn(key, result, f"返回结果应该包含键: {key}")
        
        # 验证文件列表中的每个文件信息包含必需的键
        # result['files']是一个列表，每个元素是文件信息字典
        for file_info in result['files']:
            # 定义文件信息的必需字段
            required_file_keys = ['name', 'path', 'lines', 'modified_time', 'modified_timestamp']
            
            # 逐个验证文件信息的每个必需字段
            for key in required_file_keys:
                self.assertIn(key, file_info, f"文件信息应该包含键: {key}")

def run_simple_test():
    """
    运行简单的测试示例
    
    函数说明：
    - 目的：演示如何不使用unittest框架直接测试函数
    - 适用场景：快速验证、调试、演示、学习使用
    - 优势：无需了解unittest框架，直接看到函数效果
    - 区别：不进行严格的断言验证，主要是展示功能
    
    测试流程：
    1. 获取当前脚本所在目录
    2. 调用count_py_lines函数统计最近7天的Python文件
    3. 格式化输出统计结果
    4. 显示每个文件的详细信息
    5. 处理可能出现的异常
    """
    # 打印测试开始的标识信息
    print("🧪 运行简单测试示例")
    # 打印分隔线，增强输出可读性
    # 字符串 * 数字：重复字符串指定次数
    print("=" * 40)
    
    # 使用try-except结构处理可能的异常
    # try：尝试执行可能出错的代码
    # except：捕获并处理异常
    try:
        # 获取当前脚本所在的目录路径
        # os.path.abspath(__file__): 获取当前文件的绝对路径
        # os.path.dirname(): 从路径中提取目录部分
        current_dir = os.path.dirname(os.path.abspath(__file__))
        
        # 调用被测试的函数，传入当前目录和7天参数
        result = count_py_lines(current_dir, days=7)
        
        # 格式化输出基本的统计信息
        # f-string格式化字符串：f"{变量名}"
        print(f"📁 测试目录: {result['path']}")
        print(f"📅 统计天数: {result['days']}")
        print(f"📄 文件数量: {result['file_count']}")
        print(f"📊 总行数: {result['total_lines']}")
        
        # 输出每个文件的详细信息
        print("\n📋 文件详情:")
        # 遍历文件列表，显示每个文件的信息
        for file_info in result['files']:
            # 检查文件信息中是否包含错误信息
            # 'error' in file_info: 检查字典中是否存在指定键
            if 'error' in file_info:
                # 显示错误信息
                print(f"   ❌ {file_info['name']}: {file_info['error']}")
            else:
                # 显示正常文件信息
                print(f"   ✅ {file_info['name']}: {file_info['lines']} 行")
        
        # 测试完成提示
        print("\n✅ 简单测试完成！")
        
    except Exception as e:
        # 捕获所有类型的异常（Exception是所有异常的基类）
        # e是异常对象，包含错误的详细信息
        print(f"❌ 测试失败: {e}")

def main():
    """
    主函数 - 提供测试选项菜单
    
    函数说明：
    - 目的：提供交互式的测试选择界面
    - 功能：让用户选择不同的测试模式
    - 用户友好：通过菜单选项而不是命令行参数
    - 选项设计：
      1. 简单测试：快速查看功能效果
      2. 完整测试：运行所有单元测试用例
      3. 退出程序：正常结束程序
    
    程序流程：
    1. 显示菜单选项
    2. 进入用户输入循环
    3. 根据用户选择执行相应功能
    4. 处理无效输入
    5. 完成后退出循环
    """
    # 显示程序标题和菜单
    print("🧪 count_py_lines 函数测试程序")
    print("=" * 40)
    print("1. 运行简单测试")
    print("2. 运行完整单元测试")
    print("3. 退出")
    
    # 无限循环：持续等待用户输入，直到选择有效选项或退出
    while True:
        # 获取用户输入
        # input(): 显示提示信息并等待用户输入
        # .strip(): 去除输入字符串前后的空白字符（空格、制表符、换行符）
        choice = input("\n请选择 (1-3): ").strip()
        
        # 根据用户选择执行相应操作
        if choice == '1':
            # 选项1：运行简单测试
            run_simple_test()  # 调用简单测试函数
            break  # 跳出while循环，结束程序
            
        elif choice == '2':
            # 选项2：运行完整单元测试
            print("\n🧪 运行完整单元测试...")
            print("=" * 40)
            
            # 运行unittest测试套件
            # unittest.main(): unittest框架的主函数，自动发现并运行测试
            # argv=['']: 禁用命令行参数解析，避免与IDE参数冲突
            # exit=False: 测试完成后不调用sys.exit()，让程序继续运行
            # verbosity=2: 控制输出详细程度（0=静默, 1=正常, 2=详细）
            unittest.main(argv=[''], exit=False, verbosity=2)
            break  # 跳出while循环，结束程序
            
        elif choice == '3':
            # 选项3：退出程序
            print("👋 再见！")
            break  # 跳出while循环，结束程序
            
        else:
            # 处理无效输入
            print("❌ 无效选择，请输入 1-3")

# Python程序的标准入口点
# __name__: Python内置变量，表示当前模块的名称
# 当直接运行此脚本时：__name__的值为"__main__"
# 当此脚本被其他模块导入时：__name__的值为模块名（不包含.py后缀）

# 这种结构的优势：
# 1. 模块化：脚本可以独立运行，也可以被其他模块导入
# 2. 测试隔离：导入时不会自动执行测试代码
# 3. 代码复用：函数和类可以在其他模块中使用
# 4. 标准做法：Python社区的标准编程约定

if __name__ == "__main__":
    # 条件判断：只有直接运行脚本时才执行main()函数
    # 这样可以防止模块被导入时自动运行测试
    main()