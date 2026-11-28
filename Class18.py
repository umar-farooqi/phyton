print("class18")

i = 100

while(i > 0):
    print(i)
    i -= 7
    if (i<50):
       # break
       continue
    print("this loop inside the loop")
else:
    print("this loop is ended")
