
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
