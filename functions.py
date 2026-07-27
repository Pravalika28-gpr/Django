Python 3.14.3 (v3.14.3:323c59a5e34, Feb  3 2026, 11:41:37) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
ids = [101, 102,  103, 104, 105]
print(103 in ids)
True
print(103 not in ids)
False
s = set('python')
print(s, type(s))
{'y', 'h', 'p', 't', 'o', 'n'} <class 'set'>
s = {1,2,3,1,2,3}
print(s)
{1, 2, 3}
s={1,2,3}
s.add('python')
print(s)
{1, 2, 3, 'python'}
x=true
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    x=true
NameError: name 'true' is not defined. Did you mean: 'True'?
x=True
print(x)
True
x=bool(100)
print(x)
True
x,y,z = 10,15,20

if x>y and x>z:
    print(x, 'is greater than',y,z)
elif y>x and y>x:
    print(y,'is greater than',x,z)
else:
    print(z,'is greater than',x,y)

15 is greater than 10 20

for i in range(-1,-11,-1)
SyntaxError: expected ':'
for i in range(-1,-11,-1):
    print(i)

    
-1
-2
-3
-4
-5
-6
-7
-8
-9
-10
for i in range(5):
    print('wellcome')

    
wellcome
wellcome
wellcome
wellcome
wellcome
for i in range(1,11):
    if i == 5
    
SyntaxError: expected ':'
>>> for i in range(1,11):
...     if i == 5:
...             continue
...     print(i)
... else:
...     print('finished')
... 
...     
1
2
3
4
6
7
8
9
10
finished
>>> for i in range(1,11):
...     if i == 5:
...             break
...     print(i)
... else:
...     print('finished')
... 
...     
1
2
3
4
>>> def greet():
...     print('hiii')
... greet()
SyntaxError: invalid syntax
>>> def greet():
...     print('hiii')
... 
...     
>>> greet()
hiii
>>> def greet():
...     print('hiii')
...     return 5+10
... 
>>> result=greet()
hiii
>>> def greet():
...     print('hiii')
...     return 5+10
... 
>>> result=greet()
hiii
>>> print(result)
15
>>> def greet():
...     return 'hi'
... 
>>> result = greet()
>>> print(result)
hi
>>> def get_data(**kwargs):
...     print(kwargs)
...     print(kwargs.get('id'))
... 
...    e=utils.exponent(5,3)
print(e)
>>> import utils
e=utils.exponent(5,3)
print(e)




























