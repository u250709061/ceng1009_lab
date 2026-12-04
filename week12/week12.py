# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
# a= [1,2,3,4]
# b= [5,6,7,8]
# combine_lists(a,b)
# def print_common(list1, list2):
#     for item in list1:
#         if item in list2:
#             print(item)
# a = [1,2,3,4,5]
# b= [4,5,6,7,8]
# print_common(a,b)
# def palindrome(lst):
#     if lst == lst[::-1]:
#        print("Palindrome")
#     else:
#       print("Not Palindrome")
# palindrome([1, 2, 3, 2, 1,5])

# def second(lst):
#     second=None
#     maximum=max(lst)
#     for i in lst:
#         if i !=maximum:
#             if second is None or i > second:
#                 second=i
#     return second
# print(second( [10, 3, 8, 10, 2] ))
# def filter_range(lst):
#     new=[]
#     for item in lst:
#
#         if 10<= item <= 50:
#             new.append(item)
#     return new
# a= [5,10,25,50,51,33,8]
# print(filter_range(a))
# def interleaveStrings(s1, s2):
#     result=""
#     for i in range (len(s1)):
#         result += s1[i]+ s2[i]
#     return result
# print(interleaveStrings("CAT","DOG"))
# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total =total + factorial(int(digit))
#     return total==n
# print(isStrong(145))
# passed =0
# failed = 0
# total = 0
# count = 0
# score= int(input("Enter your score: "))
# while score!=-1:
#     if score>=60:
#         passed+=1
#     else:
#         failed+=1
#     total =total+score
#     count = count+1
#     score = int(input("Enter your score: "))
# print("passed: ",passed)
# print("failed: ",failed)
# if count==0:
#     print("no score")
# else:
#     print("Average",total/count)
# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
print(list3)


