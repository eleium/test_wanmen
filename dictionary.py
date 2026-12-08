dict1 = {"cc": 10, "aa": 20, "dd": 30, "bb": 10}

dict1.values()

for key, value in dict1.items():
    print(key, value)

for key in dict1:
    print(key)

for value in dict1.values():
    print(value)

for key in sorted(dict1.keys()):
    print(key, dict1[key])

p1 = {"name": "jack", "gender": "male", "age": 18}
p2 = {"name": "peter", "gender": "female", "age": 30}
p3 = {"name": "mark", "gender": "male", "age": 39}

friend = [p1, p2, p3]

for i in friend:
    print(i["name"], i["gender"])


person1 = {
    "name": "张三",
    "age": 29,
    "friends": ["李四", "王五", "刘六"],
    "scores": {"语文": 66, "数学": 89, "英语": 70},
}
print(person1["scores"]["数学"])

j = []
for i in person1.values():
    j.append(i)
##    print(j)

# 以上代码完全等效为:
j = list(person1.values())


print(j[3]["语文"])


print(set(dict1.values()))
"""
关键字参数（调用时）

    您的理解：调用参数时的一个赋值，再传给形参。

    专业术语：通过“参数名=值”的形式，精准投递，不受位置顺序限制。

    大白话：点外卖备注“不要香菜”，指名道姓地告诉老板。

默认参数（定义时）

    您的理解：定义函数时给个默认值，传了就用传的，没传就用默认的。

    专业术语：形参在定义时被赋予初始值，如果调用时未提供实参，则使用该初始值。

    大白话：买车自带一个备用轮胎，你平时不用自己买，但你想换个更好的，随时可以自己买一个换上。"""
