print('class19')

# topic range

x = range(10)
print(x ,type(x))

#  guess  ==>  in  member ship 
guess = int(input("please enter a number"))
if (guess in x):
    print("the number in the range", guess in x)
    print("the number enter the range")
else:
    print("this number not in range")