"""
Python 函数化重构 + 单元测试 完整教程
从零基础到掌握，包含详细讲解和可运行的代码示例
"""

# ==================== 第一部分：函数化重构 ====================

"""
1. 什么是函数化重构？
函数化重构是将复杂的代码分解为更小、更专注的函数的过程
# 函数化重构的步骤：
- 将代码分解为函数
- 将函数调用组织起来
- 提取重复代码到函数中
- 删除无用的代码
- 重命名函数和变量
- 重构代码
好处：
- 代码更易读
- 更容易维护
- 可以重复使用
- 更容易测试
"""

# 示例1：重构前的代码（没有函数化）
def bad_example():
    """不好的例子：所有逻辑混在一起"""
    # 获取用户输入
    name = input("请输入你的名字：")
    age = input("请输入你的年龄：")
    
    # 验证数据
    if not name:
        print("名字不能为空")
        return
    if not age.isdigit():
        print("年龄必须是数字")
        return
    
    age = int(age)
    
    # 业务逻辑
    if age < 18:
        message = f"{name}，你还未成年"
    elif age < 60:
        message = f"{name}，你是成年人"
    else:
        message = f"{name}，你是老年人"
    
    # 输出结果
    print(message)

# 示例2：重构后的代码（函数化）
def get_user_input():
    """获取用户输入"""
    name = input("请输入你的名字：")
    age = input("请输入你的年龄：")
    return name, age

def validate_input(name, age):
    """验证输入数据"""
    if not name:
        return False, "名字不能为空"
    if not age.isdigit():
        return False, "年龄必须是数字"
    return True, ""

def get_age_message(name, age):
    """根据年龄生成消息"""
    age = int(age)
    if age < 18:
        return f"{name}，你还未成年"
    elif age < 60:
        return f"{name}，你是成年人"
    else:
        return f"{name}，你是老年人"

def good_example():
    """好的例子：函数化后的代码"""
    name, age = get_user_input()
    
    is_valid, error_msg = validate_input(name, age)
    if not is_valid:
        print(error_msg)
        return
    
    message = get_age_message(name, age)
    print(message)

# ==================== 第二部分：单元测试基础 ====================

"""
2. 什么是单元测试？
单元测试是对代码中最小可测试单元（通常是函数）进行验证的过程。

为什么要写单元测试？
- 确保代码按预期工作
- 防止修改时引入新bug
- 作为代码文档
- 提高代码质量
"""

# 示例3：需要测试的函数
def add_numbers(a, b):
    """加法函数"""
    return a + b

def is_even(number):
    """判断是否为偶数"""
    return number % 2 == 0

def get_grade(score):
    """根据分数获取等级"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# ==================== 第三部分：使用unittest进行单元测试 ====================

import unittest

class TestMathFunctions(unittest.TestCase):
    """测试数学函数的测试类"""
    
    def test_add_numbers(self):
        """测试加法函数"""
        # 正常情况
        self.assertEqual(add_numbers(2, 3), 5)
        self.assertEqual(add_numbers(-1, 1), 0)
        self.assertEqual(add_numbers(0, 0), 0)
        
        # 小数情况
        self.assertEqual(add_numbers(2.5, 3.5), 6.0)
        
        # 字符串拼接（Python的特性）
        self.assertEqual(add_numbers("hello", "world"), "helloworld")
    
    def test_is_even(self):
        """测试偶数判断函数"""
        # 偶数
        self.assertTrue(is_even(2))
        self.assertTrue(is_even(0))
        self.assertTrue(is_even(100))
        
        # 奇数
        self.assertFalse(is_even(1))
        self.assertFalse(is_even(3))
        self.assertFalse(is_even(99))
    
    def test_get_grade(self):
        """测试等级函数"""
        self.assertEqual(get_grade(95), "A")
        self.assertEqual(get_grade(85), "B")
        self.assertEqual(get_grade(75), "C")
        self.assertEqual(get_grade(65), "D")
        self.assertEqual(get_grade(55), "F")
        
        # 边界值测试
        self.assertEqual(get_grade(90), "A")
        self.assertEqual(get_grade(80), "B")
        self.assertEqual(get_grade(70), "C")
        self.assertEqual(get_grade(60), "D")

# ==================== 第四部分：更复杂的测试场景 ====================

def calculate_discount(price, is_member, years_of_membership=0):
    """
    计算折扣价格
    price: 原价
    is_member: 是否是会员
    years_of_membership: 会员年限
    """
    if price <= 0:
        raise ValueError("价格必须大于0")
    
    discount = 0
    
    if is_member:
        discount += 0.1  # 会员基础折扣
        if years_of_membership >= 5:
            discount += 0.05  # 老会员额外折扣
        elif years_of_membership >= 2:
            discount += 0.02
    
    if price > 1000:
        discount += 0.05  # 高额商品折扣
    
    final_price = price * (1 - discount)
    return round(final_price, 2)

class TestDiscountCalculator(unittest.TestCase):
    """测试折扣计算器"""
    
    def test_normal_customer(self):
        """测试普通顾客"""
        self.assertEqual(calculate_discount(100, False), 100)
        self.assertEqual(calculate_discount(1500, False), 1425)  # 高额商品折扣
    
    def test_member_discount(self):
        """测试会员折扣"""
        self.assertEqual(calculate_discount(100, True), 90)  # 10%会员折扣
        self.assertEqual(calculate_discount(100, True, 3), 88)  # 10%+2%折扣
        self.assertEqual(calculate_discount(100, True, 5), 85)  # 10%+5%折扣
    
    def test_combined_discounts(self):
        """测试组合折扣"""
        # 会员+高额商品
        self.assertEqual(calculate_discount(1500, True), 1275)  # 10%+5%+5%
        # 老会员+高额商品
        self.assertEqual(calculate_discount(1500, True, 6), 1200)  # 10%+5%+5%+5%
    
    def test_invalid_input(self):
        """测试无效输入"""
        with self.assertRaises(ValueError):
            calculate_discount(0, False)
        with self.assertRaises(ValueError):
            calculate_discount(-100, True)

# ==================== 第五部分：测试驱动开发（TDD）示例 ====================

def fibonacci(n):
    """斐波那契数列"""
    if n < 0:
        raise ValueError("输入不能为负数")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)

class TestFibonacci(unittest.TestCase):
    """测试斐波那契数列"""
    
    def test_base_cases(self):
        """测试基础情况"""
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
    
    def test_regular_cases(self):
        """测试常规情况"""
        self.assertEqual(fibonacci(2), 1)
        self.assertEqual(fibonacci(3), 2)
        self.assertEqual(fibonacci(4), 3)
        self.assertEqual(fibonacci(5), 5)
        self.assertEqual(fibonacci(6), 8)
        self.assertEqual(fibonacci(7), 13)
    
    def test_invalid_input(self):
        """测试无效输入"""
        with self.assertRaises(ValueError):
            fibonacci(-1)

# ==================== 第六部分：实用的测试工具和技巧 ====================

import tempfile
import os

def process_file_content(file_path):
    """处理文件内容的函数"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 统计行数、单词数、字符数
        lines = len(content.splitlines())
        words = len(content.split())
        chars = len(content)
        
        return {
            'lines': lines,
            'words': words,
            'chars': chars
        }
    except FileNotFoundError:
        return None

class TestFileProcessing(unittest.TestCase):
    """测试文件处理功能"""
    
    def setUp(self):
        """测试前的准备工作"""
        # 创建临时文件
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', delete=False, encoding='utf-8')
        self.temp_file.write("Hello world\nThis is a test file\nPython is awesome")
        self.temp_file.close()
    
    def tearDown(self):
        """测试后的清理工作"""
        # 删除临时文件
        os.unlink(self.temp_file.name)
    
    def test_file_processing(self):
        """测试文件处理"""
        result = process_file_content(self.temp_file.name)
        
        self.assertIsNotNone(result)
        self.assertEqual(result['lines'], 3)
        self.assertEqual(result['words'], 9)
        self.assertEqual(result['chars'], 43)
    
    def test_nonexistent_file(self):
        """测试不存在的文件"""
        result = process_file_content("nonexistent_file.txt")
        self.assertIsNone(result)

# ==================== 第七部分：Mock测试 ====================

from unittest.mock import patch, Mock

def get_weather_data(city):
    """获取天气数据（模拟API调用）"""
    # 这里假设有一个API调用
    # 为了演示，我们简化处理
    import requests
    try:
        response = requests.get(f"https://api.weather.com/{city}")
        return response.json()
    except:
        return None

class TestWeatherAPI(unittest.TestCase):
    """测试天气API（使用Mock）"""
    
    @patch('requests.get')
    def test_get_weather_success(self, mock_get):
        """测试成功获取天气数据"""
        # 模拟API响应
        mock_response = Mock()
        mock_response.json.return_value = {
            'city': 'Beijing',
            'temperature': 25,
            'weather': 'sunny'
        }
        mock_get.return_value = mock_response
        
        result = get_weather_data('Beijing')
        
        self.assertIsNotNone(result)
        self.assertEqual(result['city'], 'Beijing')
        self.assertEqual(result['temperature'], 25)
        mock_get.assert_called_once_with('https://api.weather.com/Beijing')
    
    @patch('requests.get')
    def test_get_weather_failure(self, mock_get):
        """测试API调用失败"""
        mock_get.side_effect = Exception("Network error")
        
        result = get_weather_data('Shanghai')
        self.assertIsNone(result)

# ==================== 第八部分：实践练习 ====================

def analyze_text(text):
    """
    文本分析函数
    返回：字符数、单词数、句子数、平均单词长度
    """
    if not text:
        return {'chars': 0, 'words': 0, 'sentences': 0, 'avg_word_length': 0}
    
    # 字符数（包括空格）
    chars = len(text)
    
    # 单词数
    words = text.split()
    word_count = len(words)
    
    # 句子数（简单按句号、问号、感叹号分割）
    import re
    sentences = re.split(r'[.!?]+', text)
    sentence_count = len([s for s in sentences if s.strip()])
    
    # 平均单词长度
    if word_count > 0:
        total_word_length = sum(len(word.strip('.,!?;:"\'')) for word in words)
        avg_word_length = total_word_length / word_count
    else:
        avg_word_length = 0
    
    return {
        'chars': chars,
        'words': word_count,
        'sentences': sentence_count,
        'avg_word_length': round(avg_word_length, 2)
    }

class TestTextAnalysis(unittest.TestCase):
    """测试文本分析功能"""
    
    def test_empty_text(self):
        """测试空文本"""
        result = analyze_text("")
        self.assertEqual(result['chars'], 0)
        self.assertEqual(result['words'], 0)
        self.assertEqual(result['sentences'], 0)
        self.assertEqual(result['avg_word_length'], 0)
    
    def test_simple_text(self):
        """测试简单文本"""
        text = "Hello world."
        result = analyze_text(text)
        
        self.assertEqual(result['chars'], 12)
        self.assertEqual(result['words'], 2)
        self.assertEqual(result['sentences'], 1)
        self.assertEqual(result['avg_word_length'], 5.0)
    
    def test_complex_text(self):
        """测试复杂文本"""
        text = "Hello world! How are you today? I hope you are doing well."
        result = analyze_text(text)
        
        self.assertEqual(result['words'], 10)
        self.assertEqual(result['sentences'], 3)
        self.assertGreater(result['avg_word_length'], 0)

# ==================== 运行所有测试的代码 ====================

def run_all_tests():
    """运行所有测试"""
    print("开始运行所有测试...")
    print("=" * 50)
    
    # 创建测试套件
    test_suite = unittest.TestSuite()
    
    # 添加所有测试类
    test_classes = [
        TestMathFunctions,
        TestDiscountCalculator,
        TestFibonacci,
        TestFileProcessing,
        TestWeatherAPI,
        TestTextAnalysis
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    print("=" * 50)
    print(f"测试完成！运行了 {result.testsRun} 个测试")
    print(f"失败：{len(result.failures)} 个")
    print(f"错误：{len(result.errors)} 个")
    
    if result.wasSuccessful():
        print("🎉 所有测试都通过了！")
    else:
        print("❌ 有测试失败，请检查代码")

# ==================== 主程序入口 ====================

if __name__ == "__main__":
    print("Python 函数化重构与单元测试教程")
    print("=" * 50)
    
    # 演示函数化重构的好处
    print("\n1. 函数化重构示例：")
    print("重构前的代码（bad_example）和重构后的代码（good_example）")
    print("可以看到重构后的代码更加模块化，每个函数只做一件事")
    
    # 演示各个函数的功能
    print("\n2. 测试一些基础函数：")
    print(f"add_numbers(5, 3) = {add_numbers(5, 3)}")
    print(f"is_even(4) = {is_even(4)}")
    print(f"is_even(5) = {is_even(5)}")
    print(f"get_grade(85) = {get_grade(85)}")
    
    print("\n3. 折扣计算示例：")
    print(f"普通顾客买100元：{calculate_discount(100, False)}元")
    print(f"会员买100元：{calculate_discount(100, True)}元")
    print(f"5年老会员买1500元：{calculate_discount(1500, True, 5)}元")
    
    print("\n4. 文本分析示例：")
    sample_text = "Hello world! Python is great. Let's learn programming."
    analysis = analyze_text(sample_text)
    print(f"文本：{sample_text}")
    print(f"分析结果：{analysis}")
    
    # 询问是否运行测试
    choice = input("\n是否运行所有单元测试？(y/n): ").lower()
    if choice == 'y':
        run_all_tests()
    
    print("\n教程完成！建议查看代码注释，理解每个概念。")