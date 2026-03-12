# # logic ya ku attemple password
# correct_password = "password123"
# attempts = 0

# while attempts < 3:
#     password_input = input("Tafadhali ingiza password yako: ")

#     if password_input == correct_password:
#         print("Login successfull Karibu tena")
#         break
#     else:
#         print("Password si sahihi tafadhali jaribu tena !")

#     attempts += 1

# if attempts == 3:
#     print("Umejaribu ku Login mara tatu bila\n mafanikio Account imefungwa tafanzali\n jaribu tena baada ya dakika 5")        


# # hello habari ya leo naomba tgufanye revision ya code zilizo pita
# age = 18

# if age >= 18:
#     print("Umeruhusiwa kupija kura")
# else:
#     print("hajaruhusiwa kupija kura")


# # tukija mfano mwingine wa if elif else


# scope = 75

# if scope >= 80:
#     print("Umefaulu kwa alama A")
# elif scope >= 70:
#     print("Umefaulu kwa alama B")
# elif scope >=60:
#     print("Umefauli kwa alama C")  
# elif scope >= 50:
#     print("Umefaulu kwa alama D")
# elif scope >= 40:
#     print("Umefaulu kwa alama E")
# else:  
#     print("Umefaulu kwa alama F")


# # while loop (kurudia hadi condition itakapotimia)
# i = 1
# while i <= 5:
#     print(i)
#     i += 1


# # while na if ndani kama mti wa kuamu una weza kuweka if ndani ya while loop
# jina = "John"

# while True:
#     jina_input = input("Tafadhali ingiza jina lako: ")
#     if jina_input == jina:
#         print("Hellow " + jina)
#         break
#     else:
#         print("Jina si sahihi tafadhali jaribu tena ! okay")

# # for na list
# fruits = ["apple", "ndizi", "embe", "machungwa","nanasi"]   
# for fruit in fruits:
#     print("Ninapenda", fruit)   

# Dectionary huifadhi data kwa key na value
mwanafunzi = {
    "jina": "patrice",
    "umri": 26,
    "programu": "software engineering",
    "komputer": "Dell Latitude 5490",
}

print("jina la mwanafunzi ni", mwanafunzi['jina'])
# kuongeza valu mpya kwenye dictionary
mwanafunzi["shule"] = "Ruaha Catholic University"

# kurekebisha umri
mwanafunzi["umri"] = 27 
# ku ondoa key na value yake
del mwanafunzi["programu"]
print(mwanafunzi)

# Dictionary Operation
# keys
print(mwanafunzi.keys())
# values
print(mwanafunzi.values())
# items
print(mwanafunzi.items())

# looping through dictionary
for key, value in mwanafunzi.items():
    print(key + ":", value)
