dict={
    "name" :"Sarosh",
    "age" : 23,
    "marks" : [87,45,75,76,56,85]
}

print(dict.keys())
print(list(dict.keys()))
print(len(dict.keys()))
print(dict.values())
print(dict.items())  # return all (keys,values) pairs as tuples
print(dict.get("marks"))

sub={"subject": 5}
dict.update(sub)
print(dict)