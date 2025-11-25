#32
set1 = {2, 8, 9, 15, 20}
set2 = {5, 7, 12, 14, 20}

union_set = set1.union(set2)
intersection_set = set1.intersection(set2)

print("합집합 (Union):", union_set)
print("교집합 (Intersection):", intersection_set)


#33
set1 = {6, 7, 9, 17, 20}
set2 = {5, 7, 11, 16, 20}

difference_set = set1.difference(set2)
symmetric_difference_set = set1.symmetric_difference(set2)

print("차집합 (Difference):", difference_set)
print("대칭차집합 (Symmetric Difference):", symmetric_difference_set)


#34
my_set = {3, 5, 9, 15, 20}
my_set.update([100])
print("업데이트된 Set:", my_set)


#35
a = {100, 200, 300, 400, 500}
b = {400, 500, 600, 700, 800}

a.intersection_update(b)
print("교집합 업데이트 후 a:", a)

a = {100, 200, 300, 400, 500}  
a.difference_update(b)
print("차집합 업데이트 후 a:", a)

a = {100, 200, 300, 400, 500}  
a.symmetric_difference_update(b)
print("대칭차집합 업데이트 후 a:", a)


#36
a = {100, 200, 300, 400, 500}
b = {100, 200, 300, 400, 500}

if a >= b and a <= b:
    print("동시")  
elif a >= b:
    print("상위") 
elif a <= b:
    print("부분")


#37
my_set = {2, 8, 9, 16, 20}

my_set.add(1000)
item = next(iter(my_set)) 
my_set.remove(item)

print("업데이트된 Set:", my_set)

#38
multiples = {x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0}
print(multiples)