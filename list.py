# LIST
"""
Lists are one of the built-in data types in python that allow you to store multiple items in a single variable.
"""
# Createing a list
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("The first number in the list is ", my_list[0])
print(f"The last number in the list is {my_list[-1]}")

# Adding Elements
#Using append methods
my_list.append(11)
print("The new list contains", my_list)

my_items = ["pen", " books ", "fan"]
my_items.append("bench")
print("The second and last items in the items list are: ", my_items[1].strip().title() +" and " +my_items[-1].title())

# Using Insert Methods
"""
The method will allow you to insert any item in any location within the len of the list.
"""
# let's assume we are adding an item in the forth position the list.
my_items.append("mirrow")
my_items.insert(3, "bag")
print("new items are ", my_items)

#let me add mat as the first element in the list
my_items.insert(0, "mat")
print("The updated list becomes ", my_items)

# Removing elements
my_list.remove(1)
print("new list", my_list)

#for removing multiple items in a list
for number in [1, 3, 5, 7, 9, 11]:
    if number in my_list:
        my_list.remove(number)

print("the list", my_list)

popped_item = my_list.pop()
print("This is the last element in the list", popped_item)

# Slicing
sub_list = my_list[1:3]
print(sub_list)

names = ["isah", "umar", "yusuf", "zahraddeen", "aliyu"]
print("original names", names)
names.sort()
print("sorted names", names)

nums = [5, 2, 1, 8, 9, 3]
sorted_nums = sorted(nums)
print("sorted numbers", sorted_nums)