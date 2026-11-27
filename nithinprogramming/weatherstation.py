days = int(input("How many days? "))
total = 0
frosty = 0
highest = float("-inf")  # very small starting value

for i in range(days):
    temp = float(input("Enter temperature: "))

    total = total + temp

    if temp > highest:
        highest = temp

    if temp < 0:
        frosty = frosty + 1

average = total / days

print("Average temperature:", average)
print("Highest temperature:", highest)
print("Frosty days:", frosty)
