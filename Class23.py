print('class23')

a = int(input('please enter start number'))
b = int(input('please enter the ending number'))
sum = 0
for i in range(a, b+1):
    if i%2 == 0:
        sum +=i
print('the sum of all integer between',a,'and',b, 'is',sum)