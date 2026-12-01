# 条件在while内部,有效防范死循环.
# active = True
# while active:
#     msg = input("输入名字: ")
#     if msg == "q":
#         active = False
#     else:
#         print(f"hello {msg}.")

# 判断的条件在循环内部,除非第一次就是q,否则一直死循环.
# msg = input("enter your name :  ")
# act = True
# while act:
#     if msg == "q":
#         act = False
#     else:
#         print("hello,{msg}.")


# n = 0
# while n < 5:
#     if n % 2 == 0:
#         n += 1
#         continue
#     print(n)
#     n += 1


# list1 = ["aa", "bb", "cc"]
# list2 = []

# while list1:
#     # pop()从原来的迭代器中取最后一个item.原列表失去一个item.
#     cur = list1.pop()
#     print(type(cur))
#     # title(),将item的首字母大写.
#     list2.append(cur.title())

# print(list2)  # --->['Cc','Bb','Aa']
# print(list1)  # --->[]

# 哎,又是一个获取列表的反序的方法.跟reverse/sort(reverse=True)/[::-1]差不多哦


# pets = ["dog", "cat", "bee", "pig", "cat"]

# while "cat" in pets:
#     pets.remove("cat")
#     print(type(pets.remove("cat")))

# print(pets)

# pop()是从原列表中切出来的一个元素,返回值是item,而remove()是删除列表中的一个元素.返回值为None.两个原列表都少了一个元素.


user = {}
active = True
while active:
    name = input("\n enter your name:  ")
    age = input("enter your age:  ")

    # 用key来添加字典的键值对:
    user[name] = age
    repeat = input("是否继续? 输入y/n:  ")
    if repeat == "n":
        active = False
print(user)
