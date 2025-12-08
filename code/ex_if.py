# 导入 os 模块，用于操作系统相关功能，如文件路径操作和文件存在性检查
import os

# 定义要操作的文件路径变量，这里指定为当前目录下的 "sample.txt" 文件
file_path = "sample.txt"

# 使用 os.path.exists() 函数检查文件是否存在，返回布尔值（True/False）
# if-else 条件语句：根据文件是否存在执行不同的代码块
if os.path.exists(file_path):
    # 如果文件存在，打印提示信息
    print("文件存在，读取：")
    # 打开文件并读取内容：
    # open(file_path, "r", encoding='utf-8') - 以只读模式打开文件，使用UTF-8编码
    # .read() - 读取文件的全部内容并返回字符串
    # print() - 将读取到的内容打印到控制台
    print(open(file_path, "r", encoding='utf-8').read())
else:
    # 如果文件不存在，打印英文提示信息
    print("The file does not exist. Create it and write sample content.")
    # 使用 with 语句打开文件进行写入操作：
    # with - 上下文管理器，确保文件操作完成后自动关闭文件，避免资源泄漏
    # open(file_path, "w", encoding='utf-8') - 以写入模式打开文件（如果文件不存在会创建，存在会覆盖）
    # as f - 将打开的文件对象赋值给变量 f
    with open(file_path, "w", encoding='utf-8') as f:
        # 使用文件对象的 write() 方法写入内容
        # "示例内容\n" - 要写入的字符串，\n 表示换行符
        f.write("示例内容\n")