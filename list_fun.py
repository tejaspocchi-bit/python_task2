# 1. append() – Adds an element at the end of the list

# 1. append

# Example 1
my_list = [1, 2, 3]
my_list.append(4)
print("Type append:", my_list)

# Example 2
a = ["apple", "banana"]
a.append("cherry")
print("Type append:", a)

# Example 3
b = []
b.append(10)
print("Type append:", b)

# Example 4
c = [5]
c.append(15)
print("Type append:", c)

# Example 5
d = [1, 2]
d.append([3, 4])
print("Type append:", d)

# Example 6
e = ["x", "y"]
e.append("z")
print("Type append:", e)

# Example 7
f = [True, False]
f.append(True)
print("Type append:", f)

# Example 8
g = [1.5, 2.5]
g.append(3.5)
print("Type append:", g)

# Example 9
h = [10, 20]
h.append(30)
print("Type append:", h)

# Example 10
i = []
i.append("Python")
print("Type append:", i)

#------------------------------------------------------------------------------------------------------------------------------

# 2. clear() – Removes all elements from the list

# 2. clear

# Example 1
a = [1, 2, 3]
a.clear()
print("Type clear:", a)

# Example 2
b = ["a", "b"]
b.clear()
print("Type clear:", b)

# Example 3
c = [10]
c.clear()
print("Type clear:", c)

# Example 4
d = [1, 2, 3, 4]
d.clear()
print("Type clear:", d)

# Example 5
e = []
e.clear()
print("Type clear:", e)

# Example 6
f = [True, False]
f.clear()
print("Type clear:", f)

# Example 7
g = ["Python"]
g.clear()
print("Type clear:", g)

# Example 8
h = [1.1, 2.2]
h.clear()
print("Type clear:", h)

# Example 9
i = ["x", "y", "z"]
i.clear()
print("Type clear:", i)

# Example 10
j = [100, 200]
j.clear()
print("Type clear:", j)

#------------------------------------------------------------------------------------------------------------------------------

# 3. copy() – Returns a copy of the list
# 3. copy

# Example 1
a = [1, 2, 3]
b = a.copy()
print("Type copy:", b)

# Example 2
c = ["a", "b"]
d = c.copy()
print("Type copy:", d)

# Example 3
e = [10]
f = e.copy()
print("Type copy:", f)

# Example 4
g = []
h = g.copy()
print("Type copy:", h)

# Example 5
i = [True, False]
j = i.copy()
print("Type copy:", j)

# Example 6
k = [1.5, 2.5]
l = k.copy()
print("Type copy:", l)

# Example 7
m = ["Python"]
n = m.copy()
print("Type copy:", n)

# Example 8
o = [1, [2, 3]]
p = o.copy()
print("Type copy:", p)

# Example 9
q = ["x", "y"]
r = q.copy()
print("Type copy:", r)

# Example 10
s = [100, 200]
t = s.copy()
print("Type copy:", t)

#------------------------------------------------------------------------------------------------------------------------------

# 4. count() – Counts occurrences of a value
# 4. count

# Example 1
a = [1, 2, 2, 3]
print("Type count:", a.count(2))

# Example 2
b = ["a", "b", "a"]
print("Type count:", b.count("a"))

# Example 3
c = [10, 20, 10]
print("Type count:", c.count(10))

# Example 4
d = [True, False, True]
print("Type count:", d.count(True))

# Example 5
e = [1, 1, 1, 1]
print("Type count:", e.count(1))

# Example 6
f = []
print("Type count:", f.count(5))

# Example 7
g = [2.5, 2.5, 3.5]
print("Type count:", g.count(2.5))

# Example 8
h = ["x", "y"]
print("Type count:", h.count("z"))

# Example 9
i = [1, 2, 3]
print("Type count:", i.count(4))

# Example 10
j = ["Python", "Python"]
print("Type count:", j.count("Python"))

#------------------------------------------------------------------------------------------------------------------------------

# 5. extend() – Adds elements from another list
# 5. extend

# Example 1
a = [1, 2]
a.extend([3, 4])
print("Type extend:", a)

# Example 2
b = ["a"]
b.extend(["b", "c"])
print("Type extend:", b)

# Example 3
c = []
c.extend([10, 20])
print("Type extend:", c)

# Example 4
d = [1]
d.extend((2, 3))
print("Type extend:", d)

# Example 5
e = ["x"]
e.extend("yz")
print("Type extend:", e)

# Example 6
f = [True]
f.extend([False])
print("Type extend:", f)

# Example 7
g = [1.1]
g.extend([2.2, 3.3])
print("Type extend:", g)

# Example 8
h = [10]
h.extend(range(3))
print("Type extend:", h)

# Example 9
i = ["Python"]
i.extend(["Java"])
print("Type extend:", i)

# Example 10
j = []
j.extend([])
print("Type extend:", j)

#------------------------------------------------------------------------------------------------------------------------------

# 6. index() – Returns index of first matching value
# 6. index

# Example 1
a = [1, 2, 3]
print("Type index:", a.index(2))

# Example 2
b = ["a", "b", "c"]
print("Type index:", b.index("b"))

# Example 3
c = [10, 20, 30]
print("Type index:", c.index(30))

# Example 4
d = [True, False]
print("Type index:", d.index(False))

# Example 5
e = ["Python", "Java"]
print("Type index:", e.index("Python"))

# Example 6
f = [1.5, 2.5]
print("Type index:", f.index(1.5))

# Example 7
g = [1, 2, 1]
print("Type index:", g.index(1))

# Example 8
h = ["x", "y", "z"]
print("Type index:", h.index("z"))

# Example 9
i = [100, 200]
print("Type index:", i.index(100))

# Example 10
j = ["a", "b"]
print("Type index:", j.index("a"))

#------------------------------------------------------------------------------------------------------------------------------
 
# 7. insert() – Inserts element at a given position
# 7. insert

# Example 1
a = [1, 2, 3]
a.insert(1, 10)
print("Type insert:", a)

# Example 2
b = ["a", "c"]
b.insert(1, "b")
print("Type insert:", b)

# Example 3
c = [10, 20]
c.insert(0, 5)
print("Type insert:", c)

# Example 4
d = [1]
d.insert(1, 2)
print("Type insert:", d)

# Example 5
e = []
e.insert(0, "Python")
print("Type insert:", e)

# Example 6
f = [True, False]
f.insert(1, True)
print("Type insert:", f)

# Example 7
g = [1.1, 2.2]
g.insert(2, 3.3)
print("Type insert:", g)

# Example 8
h = ["x", "z"]
h.insert(1, "y")
print("Type insert:", h)

# Example 9
i = [100]
i.insert(0, 50)
print("Type insert:", i)

# Example 10
j = ["Java"]
j.insert(1, "Python")
print("Type insert:", j)

#------------------------------------------------------------------------------------------------------------------------------

# 8. pop() – Removes element at given position
# 8. pop

# Example 1
a = [1, 2, 3]
a.pop()
print("Type pop:", a)

# Example 2
b = ["a", "b", "c"]
b.pop(1)
print("Type pop:", b)

# Example 3
c = [10, 20]
c.pop(0)
print("Type pop:", c)

# Example 4
d = [1]
d.pop()
print("Type pop:", d)

# Example 5
e = ["x", "y"]
e.pop()
print("Type pop:", e)

# Example 6
f = [True, False]
f.pop(0)
print("Type pop:", f)

# Example 7
g = [1.1, 2.2]
g.pop(1)
print("Type pop:", g)

# Example 8
h = [100, 200]
h.pop()
print("Type pop:", h)

# Example 9
i = ["Python", "Java"]
i.pop(0)
print("Type pop:", i)

# Example 10
j = [5, 6, 7]
j.pop(2)
print("Type pop:", j)

#------------------------------------------------------------------------------------------------------------------------------

# 9. remove() – Removes first occurrence of value
# 9. remove

# Example 1
a = [1, 2, 3]
a.remove(2)
print("Type remove:", a)

# Example 2
b = ["a", "b", "c"]
b.remove("b")
print("Type remove:", b)

# Example 3
c = [10, 20, 10]
c.remove(10)
print("Type remove:", c)

# Example 4
d = [True, False]
d.remove(False)
print("Type remove:", d)

# Example 5
e = ["Python", "Java"]
e.remove("Java")
print("Type remove:", e)

# Example 6
f = [1.5, 2.5]
f.remove(1.5)
print("Type remove:", f)

# Example 7
g = ["x", "y"]
g.remove("x")
print("Type remove:", g)

# Example 8
h = [100, 200]
h.remove(200)
print("Type remove:", h)

# Example 9
i = ["a", "a", "b"]
i.remove("a")
print("Type remove:", i)

# Example 10
j = [5, 6, 7]
j.remove(6)
print("Type remove:", j)

#------------------------------------------------------------------------------------------------------------------------------

# 10. reverse() – Reverses the list
# 10. reverse

# Example 1
a = [1, 2, 3]
a.reverse()
print("Type reverse:", a)

# Example 2
b = ["a", "b"]
b.reverse()
print("Type reverse:", b)

# Example 3
c = [10]
c.reverse()
print("Type reverse:", c)

# Example 4
d = [1, 2, 3, 4]
d.reverse()
print("Type reverse:", d)

# Example 5
e = []
e.reverse()
print("Type reverse:", e)

# Example 6
f = [True, False]
f.reverse()
print("Type reverse:", f)

# Example 7
g = [1.1, 2.2]
g.reverse()
print("Type reverse:", g)

# Example 8
h = ["Python", "Java"]
h.reverse()
print("Type reverse:", h)

# Example 9
i = [100, 200]
i.reverse()
print("Type reverse:", i)

# Example 10
j = ["x", "y", "z"]
j.reverse()
print("Type reverse:", j)

#------------------------------------------------------------------------------------------------------------------------------

# 11. sort() – Sorts the list
# 11. sort

# Example 1
a = [3, 1, 2]
a.sort()
print("Type sort:", a)

# Example 2
b = ["c", "a", "b"]
b.sort()
print("Type sort:", b)

# Example 3
c = [10, 5, 20]
c.sort()
print("Type sort:", c)

# Example 4
d = [1.1, 3.3, 2.2]
d.sort()
print("Type sort:", d)

# Example 5
e = [5, 4, 3]
e.sort(reverse=True)
print("Type sort:", e)

# Example 6
f = ["Python", "Java"]
f.sort()
print("Type sort:", f)

# Example 7
g = [100, 50]
g.sort()
print("Type sort:", g)

# Example 8
h = [True, False]
h.sort()
print("Type sort:", h)

# Example 9
i = [9, 1, 6]
i.sort()
print("Type sort:", i)

# Example 10
j = ["b", "a"]
j.sort()
print("Type sort:", j)
