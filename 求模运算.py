#求模运算=求余数  符号' % '.

print(7%3)
print(2%3)

#符号' // ' 地板除

print(7//3)

num=int(input('enter a number: '))
if num % 10==0:
    print(f'{num} that you input is a number who can be %')
else:
    print(f'{num}不能被10整除.')

#数学公式：被除数 = 除数 × 商 + 余数（a = b * (a // b) + (a % b)）
#不管正负，这三个符号怎么算都是自洽的。

a='被除数'
b='除数'
a//b='商'
a%b='余数'

a=b*(a//b)+(a%b)

