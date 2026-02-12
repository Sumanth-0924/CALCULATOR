def cal(a,b,c):
    if c=='+':
        return a+b
    elif c=='-':
        return a-b
    elif c=='*':
        return a*b
    elif c=='/':
        return a/b
    else:
        return 'Invalid input'
a=int(input('Enter first number'))
b=int(input('Enter second number'))
c=input('Enter one operator (=,-,*,/): ')
print(cal(a,b,c))