"""
函数化重构与单元测试练习文件
包含逐步练习，从简单到复杂
"""

# ==================== 练习1：基础函数化重构 ====================

"""
练习1.1：重构下面的代码
下面的代码没有函数化，请将其重构为多个小函数
"""

def process_student_data_unrefactored():
    """未重构的学生数据处理代码"""
    # 获取学生信息
    name = input("请输入学生姓名：")
    chinese_score = input("请输入语文成绩：")
    math_score = input("请输入数学成绩：")
    english_score = input("请输入英语成绩：")
    
    # 验证输入
    if not name:
        print("姓名不能为空")
        return
    if not chinese_score.isdigit() or not math_score.isdigit() or not english_score.isdigit():
        print("成绩必须是数字")
        return
    
    # 转换为整数
    chinese_score = int(chinese_score)
    math_score = int(math_score)
    english_score = int(english_score)
    
    # 计算总分和平均分
    total_score = chinese_score + math_score + english_score
    average_score = total_score / 3
    
    # 判断等级
    if average_score >= 90:
        grade = "优秀"
    elif average_score >= 80:
        grade = "良好"
    elif average_score >= 70:
        grade = "中等"
    elif average_score >= 60:
        grade = "及格"
    else:
        grade = "不及格"
    
    # 输出结果
    print(f"学生{name}的总分是{total_score}，平均分是{average_score:.2f}，等级是{grade}")

# 在这里写下你的重构代码
# TODO: 请将上面的代码重构为多个函数

def get_student_info():
    """获取学生信息"""
    # 在这里实现获取学生信息的逻辑
    pass

def validate_scores(chinese, math, english):
    """验证成绩输入"""
    # 在这里实现验证逻辑
    pass

def calculate_scores(chinese, math, english):
    """计算总分和平均分"""
    # 在这里实现计算逻辑
    pass

def determine_grade(average_score):
    """根据平均分确定等级"""
    # 在这里实现等级判断逻辑
    pass

def display_student_result(name, total_score, average_score, grade):
    """显示学生结果"""
    # 在这里实现显示逻辑
    pass

def process_student_data_refactored():
    """重构后的学生数据处理主函数"""
    # 在这里调用上面的函数
    pass

# ==================== 练习2：为简单函数写单元测试 ====================

"""
练习2.1：为下面的函数写单元测试
"""

def calculate_area(length, width):
    """计算矩形面积"""
    return length * width

def is_prime(n):
    """判断是否为质数"""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def celsius_to_fahrenheit(celsius):
    """摄氏度转华氏度"""
    return celsius * 9/5 + 32

# 在这里为上面的函数写单元测试
# TODO: 使用unittest为这些函数写测试

import unittest

class TestBasicFunctions(unittest.TestCase):
    """测试基础函数"""
    
    def test_calculate_area(self):
        """测试面积计算"""
        # 在这里写测试用例
        pass
    
    def test_is_prime(self):
        """测试质数判断"""
        # 在这里写测试用例
        pass
    
    def test_celsius_to_fahrenheit(self):
        """测试温度转换"""
        # 在这里写测试用例
        pass

# ==================== 练习3：重构并测试复杂函数 ====================

"""
练习3.1：重构复杂的购物车函数
"""

def calculate_shopping_cart_unrefactored(items, is_vip=False, coupon_code=None):
    """未重构的购物车计算函数"""
    total = 0
    
    # 计算商品总价
    for item in items:
        price = item['price']
        quantity = item['quantity']
        item_total = price * quantity
        
        # 检查是否有折扣
        if 'discount' in item:
            item_total *= (1 - item['discount'])
        
        total += item_total
    
    # VIP折扣
    if is_vip:
        total *= 0.9
    
    # 优惠券折扣
    if coupon_code:
        if coupon_code == "SAVE10":
            total *= 0.9
        elif coupon_code == "SAVE20":
            total *= 0.8
        elif coupon_code == "NEWUSER":
            total -= 50
    
    # 确保总价不为负数
    if total < 0:
        total = 0
    
    return round(total, 2)

# 重构这个函数
# TODO: 将上面的函数分解为多个小函数

def calculate_item_total(item):
    """计算单个商品总价"""
    # 在这里实现
    pass

def apply_vip_discount(total, is_vip):
    """应用VIP折扣"""
    # 在这里实现
    pass

def apply_coupon_discount(total, coupon_code):
    """应用优惠券折扣"""
    # 在这里实现
    pass

def calculate_shopping_cart_refactored(items, is_vip=False, coupon_code=None):
    """重构后的购物车计算函数"""
    # 在这里调用上面的函数
    pass

# 为重构后的函数写测试
class TestShoppingCart(unittest.TestCase):
    """测试购物车功能"""
    
    def setUp(self):
        """准备测试数据"""
        self.sample_items = [
            {'price': 100, 'quantity': 2},
            {'price': 50, 'quantity': 1, 'discount': 0.1},
            {'price': 200, 'quantity': 1}
        ]
    
    def test_basic_calculation(self):
        """测试基础计算"""
        # 在这里写测试
        pass
    
    def test_vip_discount(self):
        """测试VIP折扣"""
        # 在这里写测试
        pass
    
    def test_coupon_discount(self):
        """测试优惠券折扣"""
        # 在这里写测试
        pass

# ==================== 练习4：TDD练习 ====================

"""
练习4.1：使用测试驱动开发的方式实现一个密码强度检查器
要求：
- 长度至少8位
- 包含大小写字母
- 包含数字
- 包含特殊字符
返回强度等级：弱、中、强
"""

# 先写测试，再实现功能
class TestPasswordStrength(unittest.TestCase):
    """测试密码强度检查器"""
    
    def test_weak_password(self):
        """测试弱密码"""
        # 在这里写测试用例
        pass
    
    def test_medium_password(self):
        """测试中等强度密码"""
        # 在这里写测试用例
        pass
    
    def test_strong_password(self):
        """测试强密码"""
        # 在这里写测试用例
        pass

# 实现密码强度检查器
def check_password_strength(password):
    """检查密码强度"""
    # 在这里实现功能
    pass

# ==================== 练习5：Mock测试练习 ====================

"""
练习5.1：为需要外部API的函数写Mock测试
"""

import random

def get_random_quote():
    """获取随机名言（模拟API调用）"""
    quotes = [
        "生活就像骑自行车，要保持平衡就得不断前进。",
        "成功不是终点，失败也不是终结，唯有勇气才是永恒。",
        "最好的时光就是现在。",
        "梦想不会逃跑，逃跑的永远是自己。",
        "行动是治愈恐惧的良药。"
    ]
    return random.choice(quotes)

def get_user_profile(user_id):
    """获取用户档案（模拟数据库查询）"""
    # 模拟数据库查询
    profiles = {
        1: {"name": "张三", "age": 25, "city": "北京"},
        2: {"name": "李四", "age": 30, "city": "上海"},
        3: {"name": "王五", "age": 28, "city": "广州"}
    }
    return profiles.get(user_id)

# 为这些函数写Mock测试
class TestExternalDependencies(unittest.TestCase):
    """测试外部依赖"""
    
    def test_get_random_quote(self):
        """测试获取随机名言"""
        # 使用Mock来控制random.choice的返回值
        pass
    
    def test_get_user_profile(self):
        """测试获取用户档案"""
        # 在这里写测试
        pass

# ==================== 练习6：综合练习 ====================

"""
练习6.1：实现一个简单的银行账户管理系统
要求：
1. 创建账户
2. 存款
3. 取款
4. 查询余额
5. 转账

为每个功能写单元测试
"""

class BankAccount:
    """银行账户类"""
    
    def __init__(self, account_number, owner_name, initial_balance=0):
        """初始化账户"""
        # 在这里实现
        pass
    
    def deposit(self, amount):
        """存款"""
        # 在这里实现
        pass
    
    def withdraw(self, amount):
        """取款"""
        # 在这里实现
        pass
    
    def get_balance(self):
        """查询余额"""
        # 在这里实现
        pass
    
    def transfer(self, target_account, amount):
        """转账到另一个账户"""
        # 在这里实现
        pass

class TestBankAccount(unittest.TestCase):
    """测试银行账户功能"""
    
    def setUp(self):
        """准备测试数据"""
        self.account1 = BankAccount("001", "张三", 1000)
        self.account2 = BankAccount("002", "李四", 500)
    
    def test_account_creation(self):
        """测试账户创建"""
        # 在这里写测试
        pass
    
    def test_deposit(self):
        """测试存款"""
        # 在这里写测试
        pass
    
    def test_withdraw(self):
        """测试取款"""
        # 在这里写测试
        pass
    
    def test_transfer(self):
        """测试转账"""
        # 在这里写测试
        pass
    
    def test_insufficient_funds(self):
        """测试余额不足的情况"""
        # 在这里写测试
        pass

# ==================== 运行练习的代码 ====================

def run_exercises():
    """运行所有练习"""
    print("函数化重构与单元测试练习")
    print("=" * 40)
    
    print("\n1. 请先完成练习1.1的函数化重构")
    print("2. 然后完成练习2.1的单元测试")
    print("3. 接着完成练习3.1的复杂函数重构")
    print("4. 尝试练习4.1的TDD开发")
    print("5. 学习练习5.1的Mock测试")
    print("6. 最后完成练习6.1的综合练习")
    
    choice = input("\n你想查看哪个练习的解答？(1-6, 或按回车跳过): ")
    
    if choice == "1":
        print("\n练习1解答示例：")
        # 这里可以提供解答示例
    elif choice == "2":
        print("\n练习2解答示例：")
        # 这里可以提供解答示例
    # ... 其他练习的解答

if __name__ == "__main__":
    run_exercises()