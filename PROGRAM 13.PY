numbers = [12, 45, 7, 88, 24, 61, 30]

total = 0
largest = numbers[0]
evens = []

for num in numbers:
    total += num
    if num > largest:
        largest = num
    if num % 2 == 0:
        evens.append(num)

print(f"Array: {numbers}")
print(f"Sum: {total}")
print(f"Largest: {largest}")
print(f"Even numbers: {evens}")
