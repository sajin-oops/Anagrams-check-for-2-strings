def are_anagrams(str1, str2):
    return sorted(str1) == sorted(str2)

data1 = input("Enter the first string: ")
data2 = input("Enter the second string: ")

if are_anagrams(data1, data2):
    print("Anagrams")
else:
    print("Not Anagrams")

'''
O/P

Enter the first string: sajin
Enter the second string: nijas
Anagrams

'''