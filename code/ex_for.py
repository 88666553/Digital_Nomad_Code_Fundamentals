import os

#获取当前的文件路径
current_folder=os.path.dirname(os.path.abspath(__file__))

print("当前文件夹中所有 .py文件:")

# 使用 for 循环遍历当前文件夹中的所有文件
for filename in os.listdir(current_folder):
    # 检查文件是否以 .py 结尾
    if filename.endswith('.py'):
        print(f"- {filename}")

print("\n遍历完成！")
