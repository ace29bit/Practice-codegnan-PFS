#regular expressions

'''a="codegnan is in vij"
print(a)'''

'''a="codegnan\nis\tin\nvij"
print(a)'''

#rstring
'''a=r"codegnan\nis\tin\nvij"
print(a)'''

#compile() search() findall() split() sub()
#sequence character
'''\w->it matches alphanumercical
\W->it matches non alphanumerical
\d->it matches any digit
\D->it matches non-digits
\s->it represents white spaces
\S->it represents non white spaces'''

import re
a="meta mat maths map code cash cap mug dog donkey money monkey"

'''b=re.compile(r"m\w\w\w\w\w")#in compile dosn't perform any action
c=b.search(a)
print(c)'''
#search()
'''b=re.search(r"m\w+",a)
print(b)'''

#findall()
'''c=re.findall(r"m\w+",a)
print(c)
print(*c)'''

'''b=re.findall(r"c\w+",a)
print(b)
c=re.findall(r"d\w+",a)
print(c)'''

#split()
'''b=re.split(r"m",a)
e=re.split(r"\S",a)
print(b)
print(e)'''

#sub() nothing but replace
'''b=re.sub(r"maths","science",a)
print(b)'''

#task finf the digits in the following data
import re
a="hello 123 hi everyone fe87yt whats you all doing987"
b=re.search(r"\d+",a)
e=re.findall(r"\d+",a)
f=re.split(r"8",a)
g=re.sub(r"8","7",a)
h=e=re.findall(r"\D+",a)
print(b)
print(e)
print(f)
print(g)
print(h)










