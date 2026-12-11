'''
name="hari"
year=2
print(f"hi,i am {name} and i am in year {year}.")
'''
'''
productprice=float (input("enter price"))
quantity=int (input("enter no."))
total = productprice*quantity
print(total)
   '''
'''
attend=int(input("enter value:"))
if(attend>=75):
    print("allowed for exam")

else:
    print("Shortage of attendence")
    '''
'''
for i in range(1,6):
    print(f"day{i}")
   '''
'''
for i in range(1,11):
    if(i%2==0):
        print(i)

    else:
        print("odd")
'''
'''
count =3
while count>0:
    print(count)
    count-=1
    print("go")
'''
'''
skills=["python","sql","git"]
print(skills[0])
print(skills[-1])
skills.append("Linus")
skills[1]="mysql"
print(len(skills))
for s in skills:
    print(s)
'''
'''
dict={
    "name":"kaviya",
    "role":"backend",
    "stipened":100000
    }
print(dict["name"])
dict["city"]="dindigul"
dict["stipened"]=1200
for key,value in dict.items():
    print(f"{key}:{value}")
'''
'''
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
'''
'''
def countvowel(num):
    small=num.lower()
    count=0
    for ch in small:
        if ch in "aeiou":
            count+=1
    return count
name="harithra"
result=countvowel(name)
print(result)
'''
