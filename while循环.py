# 用列表的倒序

num = []
n = 0
while n < 10:
    num.append(n)
    n += 1

# sort和sorted是排大小,不是真正的倒序,但是符合题目.
# num.sort(reverse=True)
# print(num)

# 用sorted()先得到列表的备份,再倒序,返回新列表.
# print(sorted(num, reverse=True))

# reverse()倒序,跟sort()一样,直接改变了列表顺序,是对原列表的操作,返回为None.
# num.reverse()
# # print(num)

# 取消列表中括号
# for i in num:
#     print(i)

# 切片
print(num[::-1])
