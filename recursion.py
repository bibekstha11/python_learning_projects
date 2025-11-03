# # def count_dig(n):
# #     count = 0
# #     if n == 0:
# #         return 1
# #     else:
# #         while n > 0:
# #             n = n // 10
# #             count += 1
# #     return count

# # print(count_dig(1000))



# def count_digits(n, count = 0):
#     if n < 0: #for negative numbers
#         n = -n
#     if n == 0: 
#         if count == 0:
#             return 1
#         else:
#             return count 
#     else:
#         count += 1
#         return count_digits(n // 10, count)

# print(count_digits(-100))








