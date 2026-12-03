# #check if a year is leap year
# inpt = int(input("Enter Years:: "))
# if inpt%4 == 0:
#     print(f"This {inpt} is leap year")
# else:
#     print(f"This {inpt} isn't leap year")

# #check if a character is alphabet, digit and special character
# inp2 = input("Enter any character:: ")
# if inp2.isdigit():
#     print("your entered digits")
# elif inp2.isalpha():
#     print("your entered alphabet")
# else:
#     print("your entered any speical character or mixup of alphabet or digits")

# #check if alphabet is vowel or consonant
# def char_check(input3):
#     if input3.lower() in "aeiou":
#         return "yes' :) it is an vowel"
#     else:return 'Consonant'
# inp3 = input("Enter alphabet:: ")
# if inp3.isalpha():
#     print(char_check(inp3))
# else:
#     print("invalid input ;)")

# #check wether the alphabet is uppercase or lowercase
# inp4 = input("Enter your alphabet:: ")
# if inp4.isalpha():
#     if inp4.islower():
#         print("your entered lowercase")
#     elif inp4.isupper():
#         print("You entered uppercase")
# else:
#     print("invalid input")

#input a week number and print the week day

inp5 = int(input('enter week number:: '))
dict1 = {1:"Monday",2:"Tuesday",3:"Wednesday",4:"Thrusday",5:"Friday",6:"Saturday",7:"Sunday"}
print(f"{dict1.get(inp5,"invalid input")}")