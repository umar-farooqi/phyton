print('class22')

a = int(input('enter the starting number'))
b = int(input('enter the ending number'))
c = int(input('enter the number of divided by:'))
count = 0
for index in range(a,b+1):
    if (index%c == 0):
        count += 1
print('ther are',count, 'number between',a, 'and',b, 'devided by ',c)

