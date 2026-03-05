# week4 session1 list mkusanyiko wa items 
# eg matunda 'ndizi', 'maembe', 'machungwa', 'parachichi', 'nanasi', 'tufaha', 'zabibu', 'papai', 'tikiti maji', 'avocado'

matunda = ["ndizi", "machungwa", "parachichi", "mazabibu", "maembe", "nanasi", "tufaha"]
matunda.append("tango")
matunda.remove("ndizi")
print(matunda[:4]) # ina anza kwenye number 2 position up-to number 7 position 
for i in range(len(matunda)):
    print("Napenda Matunda", matunda[i])

# session 2 Tuple ni kama list lakini ni immutable 
#  tuna tumi () 
# mfano wa tuple matunga = ("ndizi", "machungwa". "parachichi", "zabibu", "tufaha",)
matunda_tuple = ("ndizi", "machungwa", "parachichi", "zabibu", "tufaha")
# matunda_tuple.remove("tango")  # This will cause an error since tuples are immutable
print(matunda_tuple[1:3])

# session 3 set 
# set = {1,2,3,4,2, 5, 6, 7, 8, 9, 10}
A = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
print(A.union(b))
print(A.intersection(b))
print(A.difference(b))

# session 4 dictiuonary 
# dictionary Gwagon = {"color": "greennavy", "model": "marcedes", "year": 2015, "price": 800000000}
Gwagon = {"color": "greennavy", "model": "marcedes", "year": 2015, "price": 800000000}

print(Gwagon["price"])