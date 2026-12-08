# def guest(persons):

#     if int(persons)>8:
#         print('sorry,there is no table')
#     else:
#         print('no.3 tabale is empty.')

# if __name__=='__main__':

#     persons=input('请输入有几个客人:  ')
#     guest(persons)


# 简单类型:str,int,bool,float等,当作实参传入形参的,这种类型不会改变:

# x=10
# def foo(y):
#     y+=1
#     print(y)

# foo(x)
# print(x)

# 复杂类型的实参传入形参,list,dictionary,set函数内部对形参改变,影响原来的实参.

# x = [10, 20, 30]
# def foo(y):
#     y[0] += 1
#     print(y[0], y)


# foo(x)
# print(x)


# 防止修改实参:用拷贝的方式先获得一个备份,对备份进行操作:
xx = [10, 30, 40]


def foo_1(y):
    # 两种方法:1,直接拷贝y.copy(),2用切片的复制方法
    # y = y.copy()
    # y = y[:]
    y[0] += 1
    print(y)


# 或者在调用的时候,先把实参拷贝:foo_1(xx[:])
# foo_1(xx[:])
foo_1(xx.copy())
print(xx)


# 不可变对象：你怎么动都没用，原封不动。

# 可变对象:只要你是在原地修改(y[0] = ...、y.append(...)、y.update(...)),原件就会跟着变。
# 但如果你重新赋值(y = ...)原件绝对不背锅。


""" 
防坑总纲：可变容器的“动”与“静”

咱们把列表(list)、字典(dict)、集合(set)的操作分成两大类:

🔴 1. 改变原容器的“破坏性操作”（原地修改）

判断特征：直接作用于原对象，返回 None(您没法用 = 接它）。

    对于列表 (list):
        append(), extend(), insert() （加东西）
        pop(), remove(), clear() （减东西）
        sort(), reverse() （重新排序或翻转）
        list[0] = "新值" （直接用索引赋值）

    对于字典 (dict):
        update(), setdefault() （加/改键值对）
        pop(), popitem(), clear() （减键值对）
        dict["新键"] = 值 （直接用键赋值）

    对于集合 (set):
        add(), update() （加元素）
        remove(), discard(), pop(), clear() （减元素）

🚨 致命陷阱：如果您写 my_list = my_list.append(1),my_list 会直接变成 None,原来的列表直接弄丢了!

🟢 2. 不改变原容器的“纯净操作”（返回新对象）

判断特征：原对象纹丝不动，会生成一个全新的容器给您。

    对于列表：
        sorted(my_list) （排序，返回新列表）
        my_list.copy() （复制出一份）
        my_list[:] （切片，返回一份）
        reversed(my_list) （返回迭代器，本身不变）

    对于字典：
        my_dict.copy() （复制出一份）
        my_dict.keys() / values() / items() （返回视图，原字典不变）

    对于集合：
        set1.union(set2) （并集，返回新集合）
        set1.intersection(set2) （交集，返回新集合）
        set1.difference(set2) （差集，返回新集合）

🎯 改变原容器，具体是怎么变的？

道爷，这得从 Python 的内存底层说起。“改变”的本质，是在内存的同一个地址上，把里面的内容替换掉。
    列表改变：比如 my_list.append("新肉")。Python 会直接在这个列表的末尾插一个指针，指向“新肉”。
    列表的长度变了，但它还是原来那个箱子。
    字典改变：比如 my_dict["新键"] = "新值"。Python 会在这个字典里哈希出一个位置，把新的键值对塞进去，
    字典的容量可能变大，但地址不变。
这就是为什么，如果您把列表/字典传给函数，函数内部用 append 或 update 修改了它，外面的原变量也会跟着变。
因为大家看的是同一个箱子。

💡 道爷，给您个“无脑防坑口诀”：

    看见 sort、reverse、append、update,默认它在搞破坏,别用 = 去接。
    想保留原数据，就加 copy() 或者用 sorted()。
    拿不准的时候，打印一下 type(返回值)。如果返回的是 None,那它就是在原对象上动刀了。
    """
