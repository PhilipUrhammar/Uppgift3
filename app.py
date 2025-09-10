#Välkomst program, namn, ålder, jobbar på miniräknare.
print("Hello, enter your first and last name below")

name = input("")

print("Hello " + name + ", please enter your age below")

age = int(input())

if age >= 15:
    (print("Access granted"))
elif age <= 15:
    (print("Access denied"))


# Kalkylator-del
print("Philips multiplicerings kalkylator")
print("Ange dina tal")

a = int(input("Första tal: "))
b = int(input("Andra tal: "))
c = a + b
print("Svar: " ,c)


#Bmi Kalkylator
print("Philips BMI kalkylator")

print("Ange din vikt i KG:")
a1 = int(input())

print("Ange din längd i CM:")
b1 = int(input())

b2 = b1 / 100

bmi = a1 / (b2 ** 2)
print("Ditt BMI är " ,bmi)

# Livet i veckor
week = age * 52
print("Din ålder i veckor är cirka" ,week)

# Viktomvandlare (från kg till lbs)
print("Ange din vikt i KG för att omvandla det till LBS")
weight = int(input())

lbs = weight * 2.2
print("Din vikt i lbs är" ,lbs)