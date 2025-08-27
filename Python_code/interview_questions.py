
"""Q1.Problem: Write a python function that takes list of integer as input and returns a new list with the elements in
reverse order.. input: [1,2,3,4,5], output: [5,4,3,2,1]"""
# lst = [1,2,3,4,5]
# lst1 = lst[::-1]
# print(lst1)
"""or"""
# lst = [1,2,3,4,5]
# lst.reverse()
# print(lst)
"""or"""
# lst = [1,2,3,4,5]
# new_lst = []
# for i in range(len(lst)-1,-1,-1):
#     new_lst.append(lst[i])
# print(new_lst)
"""or"""
# lst = [1,2,3,4,5]
# lst1 = list(reversed(lst))
# print(lst1)
"""or"""
# lst = [1,2,3,4,5]
# for i in range(len(lst)):
#     for j in range(i+i,len(lst)):
#         if lst[i] < lst[j]:
#             lst[i], lst[j] = lst[j], lst[i]
# print(lst)

"""Q2.Problem: Write a python function that takes a list of integers as input and returns the largest element ,
input:[5,10,15,2,7], output : 15."""

# lst = [5,10,15,2,7]
# lst.sort()
# print(lst[-1])

"""or"""
# lst = [5,10,15,2,7]
# output = max(lst)
# print(output)
"""or"""
# lst = [5,10,15,2,7]
# output = 10
# result = lst[0]
# for i in lst:
#     if i > result:
#         result = i
# print(result)

"""Q3.Problem:Write a python function to find the sum of all even numbers in a given list, input: [1,2,3,4,5,6,7,8,9,10],
output: 30"""
# lst = [1,2,3,4,5,6,7,8,9,10]
# sum_of = 0
# for i in lst:
#     if i % 2 == 0:
#         sum_of = sum_of+i
# print(sum_of)
"""or"""
# lst = [1,2,3,4,5,6,7,8,9,10]
# lst1 = list(filter(lambda x : x % 2 ==0,lst))
# from functools import reduce
# lst3 = reduce(lambda x ,y : x+y,lst1)
# print(lst3)

"""Q4.Problem: Write a python function that takes a list of integers as input and returns the count of even and odd 
numbers, input: [1,2,3,4,5,6], output: Even: 3, Odd: 3"""
# lst = [1,2,3,4,5,6]
# # output = Even 3, Odd 3
#
# even_count = 0
# odd_count = 0
#
# for i in lst:
#     if i % 2 == 0:
#         even_count +=1
#     else:
#         odd_count +=1
# print(f"Even:{even_count},Odd:{odd_count}")
# print("Even:{},Odd:{}".format(even_count,odd_count))

"""Q5.Problem: Write a python function that a list of integers as input and returns a new list with duplicate elements
removed, input: [1,2,2,3,4,1,5], output:[1,2,3,4,5]"""

# lst = [1,2,2,3,4,1,5]
# lst1 = []
# for i in lst:
#     if i not in lst1:
#         lst1.append(i)
# print(lst1)
"""or"""
# lst = [1,2,2,3,4,1,5]
# lst1 = set(lst)
# lst2 = []
# for i in lst1:
#     lst2.append(i)
# print(lst2)

"""Q6.Problem: You are given two lists list1, list2. Write a python program to merge these lists into a single list,
maintaiining the original order of the elements, # inputs: list1 = [1,3,5], list2 = [2,4,6], output = [1,2,3,4,5,6]"""

# list1 = [1,3,5]
# list2 = [2,4,6]
# list1.extend(list2)
# print(sorted(list1))
"""or"""
# list3 = list1+list2
# print(sorted(list3))
"""or"""
# list3 = []
# for i in list1:
#     list3.append(i)
# for j in list2:
#     list3.append(j)
# print(sorted(list3))
# """or"""
# for i in range(len(list3)):
#     for j in range(i+1,len(list3)):
#         if list3[i] > list3[j]:
#             list3[i],list3[j] = list3[j],list3[i]
# print(list3)

"""Q7.Problem: you are given two lists list1 and list2. write a python function to find elements that are common in both
lists, inputs: list1 = [1,2,3,4], list2 = [3,4,5,6], output = [3,4]"""

# list1 = [1,2,3,4]
# list2 = [3,4,5,6]
# list3 = []
# for i in list1:
#     for j in list2:
#         if i == j:
#             list3.append(i)
# print(list3)
"""or"""
# list1 = [1,2,3,4]
# list2 = [3,4,5,6]
# list3 = [i for i in list1 if i in list2]
# print(list3)

"""Q8.Problem: You are given two lists main_list and sub_list. write a python function to find all occurences of the
sub_list within the main_list
main_list = [1,2,3,4,1,2,3]
sub_list = [2,3]
output = [1,4]-indices where sublist occurs"""

# main_list = [1,2,3,4,1,2,3]
# sub_list = [2,3]
# output = [1,4]
# v = []
# v1 = []
# for i in main_list:
#         if i not in sub_list:
#             v.append(i)
# print(v)
# for j in v:
#     if j not in v1:
#         v1.append(j)
# print(v1)
"""or"""
# main_list = [1,2,3,4,1,2,3]
# sub_list = [2,3]
# new_list = [i for i in main_list if i not in sub_list]
# print(new_list)

"""removing duplicate"""
# mylist = ["a", "b", "a", "c", "c"]
# mylist = list(dict.fromkeys(mylist))
# print(mylist)
"""or"""
# lst = []
# for i in mylist:
#     if i not in lst:
#         lst.append(i)
# print(lst)

"""Q9.Problem: Write a program that takes a nested list as input and return a flattened list containing all the elements 
in the original list.
nested_list = [[1,2], [3,[4,5]], [6]]
output = [1,2,3,4,5,6]
"""
# nested_list = [[1,2], [3,[4,5]], [6]]
# # nested_list = [1, 2, [3, 4, [5, 6]], 7, 8]
# output = []
# for i in nested_list:
#     try:
#         i[0]
#         for j in i:
#             try:
#                 j[0]
#                 for k in j:
#                     output.append(k)
#             except:
#                 output.append(j)
#     except:
#         output.append(i)
# print(output)

"""or"""
# nested_list = [[1,2], [3,[4,5]], [6]]
# output = []
#
# for i in nested_list:
#     if isinstance(i,list):
#         for j in i:
#             if isinstance(j , list):
#                 output.extend(j)
#             else:
#                 output.append(j)
#     else:
#         output.append(i)
# print(output)
"""OR"""

# def nested_lst(lst):
#     lst1 = []
#     for i in lst:
#         if isinstance(i,(list,tuple,dict)):
#             lst1.extend(nested_lst(i))
#         else:
#             lst1.append(i)
#
#     return lst1
# lst = [1,2,[3,4,],{'1':'2'},('a','b')]
# f = nested_lst(lst)
# print(f)


"""Q10.Problem: Write a function that takes a nested list and an elements as input and returns the number of times the 
element occurs in the list.
nested_list = [[1,2,3],[3,2,[3,4]],[3,1]]
elements = 3
output = Element 3 occurs 4 times."""

# nested_list = [[1,2,3],[3,2,[3,4]],[3,1]]
# output = []
# elements = 3
# counts = 0
# for i in nested_list:
#     if isinstance(i,list):
#         for j in i:
#             if isinstance(j , list):
#                 output.extend(j)
#             else:
#                 output.append(j)
#     else:
#         output.append(i)
# # print(output)
# for count in output:
#     if count == elements:
#         counts +=1
# print("Elements 3 ,Occurce {}".format(counts))


"""Q11.a given tuple input = (1,2), output = (1, 2, 1, 2, 1, 2)"""
# t = (1,2)
# s = t*3
# print(s)

"""Q12.PRINT COMMON ELEMENTS IN THE GIVEN DICTIONARY"""
# dic1 = {"a":1,"b":2,"c":3,"f":6,"j":9}
# dic2 = {"d":4,"e":5,"c":3}

# for k,v in dic1.items():
#     for k1,v1 in dic2.items():
#         if k == k1:
#             print(k,v)

"""OR"""
# for k in dic1:
#     if k in dic2:
#         dic1[k] == dic2[k]
#         print(k, dic2[k])

"""Q13.REMOVING 1ST KEY AND VALUE TO THE GIVEN DICTIONARY"""
# dic = {"a":1, "b":2,"c":3}
# d = {}
# val = "a"
# for k, v in dic.items():
#     if k !=val:
#         d[k] = v
# print(d)

"""Q14.CONVERTING DICIMAL TO BINARY"""

# num = 12
# output = ""
# for i in range(4):
#     d = num % 2
#     output = str(d) + output
#     v = num//2
#     num = v
# print(output)

"""Q15.CONVERTING BINARY TO DECIMAL"""
# n = "1001"
# d = 0
# for i in range(len(n)):
#     if n[i] == "1":
#         d += 2 ** int(i)
# print(d)

"""Q16.Input = '4a3b2c', output = 'aaaabbbcc'"""

# s = "4a3b2c"
# s1 = ''
# for i in s:
#     if i.isdigit():
#         d = int(i)
#     else:
#         s1 +=d*i
# print(s1)

"""Q17.Input = 'aaaabbbcc', output = '4a3b2c'"""

# s = "aaaabbbcc"
# val = ''
# d = {}
# for i in s:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1
# for k,v in d.items():
#     val = val+str(v)+k
# print(val)


"""Q18.Input = 'a3b2c4', output = 'aaabbcccc'"""
# s = 'a3b2c4'
# s1 = ""
# for i in s:
#     if i.isalpha():
#         d = i
#     else:
#         s1 += d*int(i)
# print(s1)

"""Q19.REMOVING DUPILCATE ELEMENTS GIVEN STRING"""

# s = "aaaaabbbbbcccwwssddffggjklmdjhn"
#
# s1 = ""
# for i in s:
#     if i not in s1:
#         s1 += i
# print(s1)

"""Q20.Input = 'B4A1C3', output = 'ABC134'"""
# s = "B4A1C3"
# s1 = []
# s2 = []
# for i in  s:
#     if i.isalpha():
#         s1.append(i)
#     else:
#         s2.append(i)
# print("".join(sorted(s1)) + "".join(sorted(s2)))


"""Q21.input = {1:2,3:4,5:6, 7:[8,9,10],11:12}"""
"""outout = [1,2,3,4,5,6,7,8,9,10,11,12]"""

# d = {1:2, 3:4, 5:6, 7:[8,9,10], 11:12}
# d1 = []
# d2 = []
# for k, v in d.items():
#     d1.append(k), d1.append(v)
#
# for i in d1:
#     if isinstance(i,list):
#         d2.extend(i)
#     else:
#         d2.append(i)
# print(d2)


"""Q22.Polindram with function"""
# def polindram():
#     str1 = input("Enter a data:")
#     str2 = str1[::-1]
#     if str1 == str2:
#         print("Given data is polindram")
#     else:
#         print("Given data is not a polindram")
#
# polindram()

"""Q23.SUM OF THE GIVEN NUMBER"""

# number = 12345
# num = str(number)
# sum_of = 0
# for i in num:
#     sum_of = sum_of + int(i)
# print(sum_of)

"""OR"""
# number = 12345
# d = 0
# for i in str(number):
#     d += number%10
#     v = number//10
#     number = v
# print(d)

"""OR"""
"""without converting int to str"""
# num = 12345
# sum_of_digit = 0
# while num > 0:
#     digit = num%10
#     sum_of_digit += digit
#     value = num//10
#     num = value
# print(sum_of_digit)

"""Q24. Print ODD and EVEN number in given list, list1 = [1,2,3,4,5,6]"""

# list1 = [1,2,3,4,5,6]
# even = []
# odd = []
# for i in list1:
#     if i % 2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)
# print(len(even))
# print(odd)

"""Q25. READ A FILE AND PRINT OUT NUMBER OF LINES IN IT."""

# with open(r"C:\Users\sbalirax\OneDrive - Intel Corporation\Desktop\Name_Shashikant.txt") as file:
#     content = len(file.readline())
#     # content1 = file.readline()
#     print(content)
#     # print(content1)

"""Q26.FIND OUT DUBLICATES FROM A LIST"""

# lst = [1,2,3,4,5,1,2,3,6,7,8,9]
# unique = []
# repited = []
# for i in lst:
#     if i not in unique:
#         unique.append(i)
#     else:
#         repited.append(i)
# print(unique)
# print(repited)

"""Q27.REMOVE EMPTY LIST FROM A LIST"""

# lst = [5, 6, [], 3, [], [], 9]
#
# lst1 = []
# for i in lst:
#     if isinstance(i, list):
#         lst1.extend(i)
#     else:
#         lst1.append(i)
# print(lst1)

"""using python function"""
# def remove_empty_list(lst):
#     lst1 = []
#     for i in lst:
#         if isinstance(i, list):
#             lst1.extend(i)
#         else:
#             lst1.append(i)
#     return lst1
# print(remove_empty_list([5, 6, [], 3, [], [], 9]))


"""Q28. write a programm print even and odd numbers using lambda fun"""

# lst = [1,2,3,4,5,6,7,8,9,10]
# lst1 = list(filter(lambda x : x % 2 == 0, lst))
# lst2 = list(filter(lambda x : x % 2 != 0, lst))
# print(lst1)
# print(lst2)

"""Q29. write a program to reverse a list without using slicing[::-1] and inbuilt function"""

# lst = [1,2,3,4,5]
# lst1 = []
# for i in range(len(lst)-1,-1,-1):
#     lst1.append(lst[i])
# print(lst1)

"""Q30. Sum of nested list to 30, list = [1,2,0[1,2,[2,9],[1,3],4]2,3]"""

# nested_lst = [1,2,0,[1,2,[2,9],[1,3],4],2,3]
# lst = []
# for i in nested_lst:
#     if isinstance(i, list):
#         for j in i:
#             if isinstance(j ,list):
#                 lst.extend(j)
#             else:
#                 lst.append(j)
#     else:
#         lst.append(i)
# print(sum(lst))

"""Q31. What is decorator write a python programm"""

"""Decorator: A decorator is a function that takes another function as an argument and returns a new function that 
enhances or modifies the behavior of the original function."""

# def my_decorator(func):
#     def wrapper():
#         print("Somthing happend before func called:")
#         func()
#         print("Somthing happned after func called:")
#     return wrapper()
# @my_decorator
# def say_hello():
#     print("Hello")
# say_hello

"""Q32. Sum of pairs of 2 elements should be equal to target value but instead of values their indices should be 
returned.list = [1,2,5,6,4,7], target = 7"""
import itertools
#1)_______________
# lst = [1,2,5,6,4,7]
# target = 7
#
# pair = []
# for i , j in itertools.combinations(range(len(lst)),2):
#     if lst[i] + lst[j] == target:
#         pair.append((i,j))
# print(pair)
#2)______________________
# lst = [2,8,4,7,5,1]
# lst = [0,8,4,6,9,1,2,5,3,7]
# target = 9
# pair = []
# for i, j in itertools.combinations(range(len(lst)),2):
#     if lst[i] + lst[j] == target:
#         pair.append((i,j))
# print(pair)

"""Q33.input_str = "aaabcb"
expected_output = "3a2bc"""""
# input_str = "aaabcb"
# dic = {}
# for i in input_str:
#     if i in dic:
#         dic[i] += 1
#     else:
#         dic[i] = 1
# result = ""
# for k, v in dic.items():
#     if v > 1:
#         result += f"{v}{k}"
#     else:
#         result += k
# print(result)

"""Q34. Print Duplicate number and alpha"""
# lst = [1,3,5,7,2,4,5,6,"a","25",3,1]
# removed_duplicate_num = []
# duplicate_num = []
# alpha = []
# for i in lst:
#     if isinstance(i, int):
#         if i not in removed_duplicate_num:
#             removed_duplicate_num.append(i)
#         else:
#             duplicate_num.append(i)
#     if isinstance(i, str) and i.isalpha():
#         alpha.append(i)
# print(duplicate_num)
# print(alpha)

"""Q35. Print the common elements given two list # lst1 = [1,2,3,4,5]
# lst2 = [3,4,6,9,12] using list comphrence"""

# lst1 = [1,2,3,4,5]
# lst2 = [3,4,6,9,12]
# lst3 = []
# for i in lst1:
#     if i in lst2:
#         lst3.append(i)
# print(lst3)
"""Using list comphrence"""
# lst3 = [i for i in lst1 if i in lst2]
# print(lst3)

"""Print which elemnts %3==0 in lst2 = [3,4,6,9,12] """
# l = list(filter(lambda x: x % 3 == 0, lst2))
# print(l)

"""Q36.Sort a dict"""

d = {'1': 'one', '0': 'zero', '3': 'three', '-2': '-two'}
# print(dict(sorted(d.items())))

#OR
"""Without using inbuilt fun"""
# keys =list(d.keys())
# for i in range(len(keys)):
#     for j in range(i, len(keys)):
#         if keys[i] > keys[j]:
#             keys[i],keys[j] = keys[j], keys[i]
# print(keys)
#
# s = {}
# for key in keys:
#     s[key] = d[key]
# print(s)

"""Q37.Print Longest common prefix"""
lst = ["flour", "fly", "flit"]

lst = [word.lower() for word in lst]
px = lst[0]
for word in lst[1:]:
    i = 0
    while i < len(px) and i < len(word) and px[i] == word[i]:
        i += 1
    px = px[:i]
    if not px:
        break
print(px)


"""Q38.sort dictionary keys and print each key with its corresponding value"""
# input_str = "which is better python 2 or python 3"
# str_split = input_str.split()
# dic = {}
# for item in str_split:
#     if item in dic:
#         dic[item] += 1
#     else:
#         dic[item] = 1
#
# print(dict(sorted(dic.items())))

#OR
# input_str = "which is better python 2 or python 3"
# str_split = input_str.split()
# dic = {}
# d = list(dic.keys())
# for i in range(len(d)):
#     for j in range(i, len(d)):
#         if d[i] > d[j]:
#             d[i], d[j] = d[j], d[i]
# d = sorted(dic.keys())
#
# print(d)
#
# for key in d:
#     print((key, dic[key]))


"""Q39 Print Three Largest sentence from given string"""

st = """i am shashikant i have 5 years expreiance in IT.
      i am from Gulbarga my current organization is Intel.
      i have graduated from JNIMT Delhi India.
      my Father is Bussinesman.
      i would like to visit singapur and mallesia.
      python is a powerful program."""

sentences = [s.strip() for s in st.split('.') if s.strip]
sorted_s = sorted(sentences, key= len, reverse=True)
s_3 = sorted_s[:3]
print("Three largest sentences")
for i, sentence in enumerate(s_3, 1):
    print(f"{i}, {sentence}")
