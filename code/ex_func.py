import os

def read_or_create(file_path):
    """
    读取文件，如果文件不存在则创建并写入示例内容
    
    Args:
        file_path (str): 文件路径
    
    Returns:
        str: 文件内容（如果是新创建的文件，返回写入的内容）
    """
    if os.path.exists(file_path):
        print("文件存在，读取：")
        content = open(file_path, "r", encoding='utf-8').read()
        print(content)
        return content
    else:
        print("The file does not exist. Create it and write sample content.")
        with open(file_path, "w", encoding='utf-8') as f:
            f.write("示例内容\n")
        return "示例内容\n"

def main():
    """主函数"""
    file_path = "sample.txt"
    read_or_create(file_path)

if __name__ == "__main__":
    main()