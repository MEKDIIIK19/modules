n = 6

total = 0

for i in range(1, n + 1):

    if i % 2 == 0:

        print("Even number:", i)

        total = total + i

print("The sum of even numbers is:", total)