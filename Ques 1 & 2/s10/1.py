'''1]i) Write a python programme to generate integer pint list, store three integer, count, even    
integers, convert input to integer. '''

nums = []

for i in range(3):
    n = int(input("Enter number: "))
    nums.append(n)

even_count = 0

for n in nums:
    if n % 2 == 0:
        even_count += 1

print("List:", nums)
print("Even count:", even_count)