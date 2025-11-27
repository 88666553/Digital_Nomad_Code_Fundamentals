# calc_day1.py
while True:
    expr = input(">>> 请输入算式（如 3 + 4)，q 退出：").strip()
    
    if expr.lower() == 'q':
        print("Bye~")
        break
    try:
        a, op, b = expr.split()
        a, b = float(a), float(b)
        if op == '+':
            print(a + b)
        elif op == '-':
            print(a - b)
        elif op == '*':
            print(a * b)
        elif op == '/':
            print(a / b if b != 0 else "除零错误")
        else:
            print("不支持的运算符")
    except ValueError:
        print("格式错误，请用「数字 运算符 数字」")


#把 + - * / 封装成函数 calc(a, op, b)
def calc(a: float, op: str,b: float) -> float:
    """ 返回a op b的结果,非法运算符抛 ValueError。"""
    match op:
        case '+': return a + b
        case '-':return a - b
        case '*':return a * b
        case '/':
            if b == 0:
                raise ZeroDivisionError("除零错误")
            return a / b        
        case _: raise ValueError(f"不支持的运算符: {op}")

##主程序
try: 
    result = calc(a , op, b)
except (ValueError, ZeroDivisionError) as e:
    print('错误'.e)
else:
    print(result)

#测试
if __name__ == "_ _main_ _ ":
    assert calc(3, '+',4) == 7
    assert calc(10, '/',0)  #应抛出 ZeroDivisionError
    print("所有测试通过")
