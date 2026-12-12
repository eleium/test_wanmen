# def foo(a, b):
#     # num = a+b
#     # return num
#     # 变形:
#     return a + b


# foo(1, 2)
# # 3    这就是:用返回值替代函数调用本身
# # 此时运行函数foo(a,b),函数就运行a+b,得到3.
# # 函数得到运算结果 3,return回去,就是把结果 3,替代 调用函数的位置:也就是替代foo(1,2):
# # 调用函数的位置,被结果替代.
# print(foo(1, 2))
# # 先执行foo(1,2)得到返回值,当作参数传给print()函数:函数本身可以被当作参数传该函数.
# print(foo(1, 2), 3)


"""
函数的返回值,可以是: int ,str,list,dict,set,bool,None,or function"""


# 如果没有返回,就默认返回了一个 None:


# def func(a, b):
#     number = a + b


# print(func(2, 3))
# # 此时,打印的是None,因为函数func()没有return 值,默认的返回了None:
'''当 Python 执行完第 2 行，发现下面没代码了，它就会自动走到函数的“出口”。
因为一路上都没碰到 return,Python 遵循底层规则：“如果函数自然结束且没有 return,默认自动返回 None。”'''


#那么,return后面不跟东西,是啥意思?

def func1(a,b):
    number=(a+b)
    return

print(func1(2,3))
'''当 Python 执行到第 3 行，看到光秃秃的一个 return 时，它心里想的翻译是：“执行到这里就结束函数，并且返回 None。”
在这个瞬间，虽然你前面算出了 number = 5,但 Python 并没有把 5 交出去。函数就此打住，把 None 塞给了外面的 print()。
既然都是返回 None,那写一个不跟东西的 return 岂不是多此一举？
其实，它在编程里有一个非常实际的用途：提前结束函数（相当于“紧急刹车”'''