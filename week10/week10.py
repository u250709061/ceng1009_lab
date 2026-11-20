# mylist = [76,92.3,"hello",True,4,76]
# mylist.append("apple")
# mylist.append(76)
# mylist.insert(3,"cat")
# mylist.insert(0,99)
# print(mylist)
# print(mylist.index("hello"))
# print(mylist.count(76))
# mylist.remove(76)
# print(mylist)
# mylist.pop(mylist.index(True))
# print(mylist)
# def squer(numbers):
#     total =0
#     for number in numbers:
#         total = total+number**2
#     return total
# list= [3,4,5]
# print(squer(list))
# def sum_numbers(list):
#     sum = 0
#     for number in list:
#         if number % 2 == 0:
#             sum += number
#     return sum
# my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(sum_numbers(my_list))
# def count_words(words):
#     count = 0
#     for word in words:
#         if len(word) == 5:
#             count += 1
#     return count
# my_list = ["apple", "banana", "cherry", "grape", "apple"]
# print(count_words(my_list))
# def sum_until_even(num):
#     sum = 0
#     for number in num:
#         if number % 2 == 0:
#             break
#         sum += number
#     return sum
# my_list = [1, 3,3,7,5,6]
# print(sum_until_even(my_list))
# def find_sam(list):
#     index = 0
#     for item in list:
#         if item == "sam":
#             index += 1
#
#         index = index +1
#     return index
# mylist= ["joe","ali","veli","sam","sami"]
# print(find_sam(mylist))
# def replace(s, old, new):
#     pieces = s.split(old)
#     return new.join(pieces)
# def test (actual, expected):
#     if actual == expected:
#         print("PASSED")
#     else:
#         print("FAILED")
#
# test(replace("Mississippi","i","I"),"MIssIssIppI")
# def testmax(list):
#     max = 0
#     for i in list:
#         if i > max:
#             max = i
#     return max
# mylist = [1,2,3,4,5,6,7,8,9,10]
# print(testmax(mylist))