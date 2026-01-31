# 1
lst = []
for i in range(1, 11):
    lst.append(i)

# 2
name = input("Ismingizni kiriting: ")
letters = list(name)

# 3
numbers = []
numbers.append(int(input("Son kiriting: ")))

# 4
new_list = lst + numbers

# 5
a = [1, 2]
b = [3, 4]
c = [5, 6]
empty = []
empty.extend(a)
empty.extend(b)
empty.extend(c)
