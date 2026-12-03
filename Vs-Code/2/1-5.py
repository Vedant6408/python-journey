# #Check user input integer is positive negative or zero.
# try:
#     usrinp = int(input("Enter your number:: "))
#     if usrinp > 0:
#         print("number is positive")
#     elif usrinp < 0:
#         print("number is negative")
#     else:
#         print("number is zero")
# except:
    # print("Invalid input")

#Check user input is even or odd

while True:
    userin = int(input("enter your number:: "))
    if userin%2 == 0:
        print("even")
        break
    elif userin%2 == 1:
        print('odd')
        break
    else:
        print("Invalid input")
        