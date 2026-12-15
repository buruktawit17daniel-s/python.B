print("hello")
print("i am in ambasador now")
#we use variables to assign data type 
#string 
first_name = 'Buruktawit'
print(first_name)
# an f string use to disblay the data in the variable in the quotation of print
# if we write the variable outside after the quotation we need comma before that
print(f"hello",first_name)
print(f'helo {first_name}')
#we can't use these things in variable, numbers at the begining, space, special char, reserved keywords like if... 
num_of_students=120 
print(f"there are {num_of_students} students in our class")
#we can't use "" for number variable because it will be string instead 
GPA=4.0
print(F"This year my gpa is gonnna be {GPA}")
study_abroad=True 
if study_abroad:
  print("I am going to study abroad")
else :
  print("I am goig to study in Ethiopia")

ur_age=input("How old are you: ")
ur_age=float(ur_age)
ur_age1=int(ur_age)
print(ur_age)
print(ur_age1)
day= (ur_age - ur_age1) * 365
day1= int(day)
hour= (day-day1)*24
hour1= int(hour)
min=(hour-hour1)*60
min1=int(min)
sec=(min-min1)*60
print(f"You live for {ur_age1} years, {day} days, {hour} hours, {min} minuets, and {sec} seconds ")
print(" ")
print("so hey I officially start codding in github and vscode")
name = input("what is ur name:")
age = int(input('how old were you:'))
age = age + 1 
print("Happy Birthday")
print("you are", age, "years old")
