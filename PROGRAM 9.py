
def find(number):
    max=number[0]
    for num in number:
        if num>max:
            max=num
            num+=num
            return max
maxnum=[12,45,67,89,90]
result=find(maxnum)
print(result)
