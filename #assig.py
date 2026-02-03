#List 
book_num=[101,102,103,104]
print(book_num)

print("last elements:",book_num[-1])
print("third elements:",book_num[2])
print("first elements:",book_num[0])

#updation
book_num[0]=100
print("updated list:",book_num)
book_num.append(105)
book_num.insert(0,99)
book_num.extend([106,107])
print("after adding elements:",book_num)
book_num.remove(99)
del book_num[0]
print("list after deleting 2 items:",book_num)

book_num.clear()
print("after using clear function :",book_num)

book_num=[101,102,103,104,101,102,101]
# operations
print("length of the list:",len(book_num))
print("max:",max(book_num))
print("min:",min(book_num))
print("count of 101",book_num.count(101))

book_cpy=book_num.copy()
book_cpy.sort(reverse=True)
print("Descending sorting:",book_cpy)

book_cpy.sort()
print("Ascending sorting :",book_cpy)

book=book_num.copy()
book.reverse()
print("reversed list:",book)

#looping
for book in book_num:
    if(book_num==101):
        print("duplicate book")
    print(book)

cube=[]
for x in book_num:
    cube.append(x*x*x)
print("cube of book numbers :",cube)


#TUPLES 
t1=(1,2,3,4)
t2='a','i','o','e','u'
t3=(10,20,30,40)

print("first element:",t1[0])
print("last element:",t2[-1])

#looping
for n in t1:
    print(n)

#opertaions
print("length :",len(t2))
print("max:",max(t3))
print("sum :",sum(t3))

print("sorted :",tuple(sorted(t2)))

#membership test
print("is 9 present in t1 tuple?",9 in t1)

#enumeration
for i,c in enumerate(t2,start=1):
  print(i,c)

#DICTIONARIES
d1={"name":"lilakshi","course":"bsc","age":19}
d2=dict(a=1,b=2)
d3=dict([("x",10),("y",20)])

print(d1["name"])
print(d1.get("age"))
print(d1.get("address","not found default"))

#updation
d1["age"]=20
print("after updating age:",d1)

delte=d1.popitem()
print("pop item:",delte)
print(d1)

d1.clear()
print("after clearing:",d1)

print("keys:",d2.keys())
print("values:",d2.values())
print("items:",d2.items())

d2.update({"d":4,"e":5})
print("after merging:",d2)

bio={"name":"lilak"}
bio.setdefault("age",19)
print(bio)

d2_cpy=d2.copy()
print("copied:",d2_cpy)

print("if f is present in d2:","f" in d2)

#looping
for key in d3:
    print("key:",key,"value:",d3[key])


#SET
wonders={"taj mahal","great wall","machu picchu","colosseum","petra","chichen itza","christ the redeemer"}
s1={10,20,30}
s2={1,2,3}

s1.add(40)
print("after adding an element:",s1)

s1.remove(10)
print("after removing first element:",s1)

#membership test
print("is 10 present in s1?",10 in s1)

#operations
print("union:",s1|s2)
print("intersection:",s1&s2)
print("differenece:",s1-s2)
print("symm difference:",s1^s2)

#inplace updates
s1|={90,80}
print("in place union:",s1)

s1&={10,20,200}
print("keep intersection:",s1)

s1-={4}
print("in place difference:",s1)

s1^={2,90}
print("in place sym diff:",s1)

#subsets and supersets
a={1,2}
b={2,3,4}
c={1,5}
print("is a subest of b:",a.issubset(b))
print("is b superset of a:",b.issuperset(a))

print("disjoint:",b.isdisjoint(c))

#copying sets
set_cpy=s1.copy()
print("copied set:",set_cpy)

#removing duplicates
lst={1,2,4,1,4,1,5,6}
uniq=set(lst)
print("unique:",uniq)
