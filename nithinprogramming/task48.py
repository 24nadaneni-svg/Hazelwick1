height = int(input("Enter the height of triangle"))
for row in range(1,height+1):
    for star in range(row):
        print("*",end="")
    print()