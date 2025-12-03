#hamlet词频统计
excludes = {"the","you","a","i","my","in","of","and","lord","to","it","that","at",}
def getText():
    txt = open("hamlet.txt", "r").read()
    txt = txt.lower()
    for ch in '!"#$%@()*+,-./:;<=>?[\\]^_{|}~`':
        txt = txt.replace(ch, " ")
    return txt

hamletTxt = getText()
words = hamletTxt.split() #自动以空格区分单词
counts = {} #定义一个空字典

for word in words:
    counts[word] = counts.get(word,0) + 1 #词频计数加一

for words in excludes:
    del(counts[word])

items = list(counts.items())
items.sort(key = lambda x:x[1], reverse = True)

for i in range(10):
    word, count = items[i]
    print("{0:<10}{1:>5}".format(word,count))
#但是文本中出现了很多冠词连词等 需要构建排除词库
