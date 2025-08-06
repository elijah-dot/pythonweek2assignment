#list

my_list = []   # Initialize an empty list
print("initial list:", my_list)  # Output should show an empty list

# Adding elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)       

print(my_list) # Output should show the list with elements 10, 20, 30, 40

# Inserting an element at a specific position
inserted_value = my_list.insert(1, 15)  # Insert 15 at index 1
print("after placing 15 in the second position:",my_list)  # Output should show the list with 15 inserted at index 1

# Extending the list with another list
another_list = [50, 60, 70]
my_list.extend(another_list)  # Extend my_list with another_list
print("extended list:",my_list)  # Output should show the extended list with elements from another_list added


# removed_value = my_list.remove(30)  # Remove the first occurrence of 30

# Removing the last element from the list
my_list.pop()
print("after removing last element:",my_list)  # Output should show the list after removing the last element



#
my_list.sort()  # Sort the list in ascending order
print("after sorting in assending order:",my_list)  # Output should show the sorted list

if 30 in my_list:
    print("Found at position!", my_list.index(30))
else:
    print("Not found")


