#python的for循环输出1到100
#1 range()
for num in range(1,101):
    print(num)
##range(a, b) 会生成 左闭右开 的整数序列（包含a，不包含b），
##因此输出 1 到 100 需用 range(1, 101)：
#2 输出在同一行（用空格分隔）
for num in range(101):
    print(num, end="")
##如果需要将 1 到 100 打印在同一行，
##可给 print() 加 end=" " 参数（默认end="\n"是换行）：
#3 通过列表推导式 + 循环（进阶）
nums = [i for i in range(1,101)]
for num in nums:
    print(num)
##先生成 1 到 100 的列表，
##再循环输出（功能同上，适合需要保存序列的场景）














