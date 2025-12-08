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
