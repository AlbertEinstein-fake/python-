


def repeat():
    print("happy birthday to you")

def birthday(name):
    repeat()
    repeat()
    print("happy birthday dear {}".format(name))
    repeat()

#<函数名> = lambda a， b ：a+b
function = lambda x, y :x + y
type(function)

def dup(str, times = 2):
    print(str*times)
dup("shit",4)

#可变参数
def vfunc(a, *b):
    print(type(b))
    for n in b:
        a += n
        return a

#局部变量和全局变量
n = 1
def func(a, b):
    global n #表示是全局变量 global可以在函数内使用全局变量
    n = b  #b原来为局部变量 现在变为了全局变量
    return a*b

n, s = 10, 100
def fact(n):
    global s
    for i in range(1, n+1):





#局部变量为组合数据类型且未创建，等同于全局变量
ls["F", "f"]
def func(a):
    ls = []
    ls.append(a)
    return 

#datetime库
from datetime import datetime
