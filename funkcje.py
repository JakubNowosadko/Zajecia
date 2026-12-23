# def funk(a):
#     return (f"witaj, {a}")
#
# print(funk("mnie"))
#
# def dodawanie(b,c,e):
#     return b+c+e
#
# def odejmowanie(b,c,e):
#     return b-c-e
#
# print("dodawanie: ",dodawanie(2,6,1))
# x = 12
# y = 2
# z = 8
# print("odejmowanie: ",odejmowanie(x,y,z))
#
# def kalk(a,b,c):
#     znak = input("podaj znak: ")
#     if znak == "+":
#         return dodawanie(a,b,c)
#     elif znak == "-":
#         return odejmowanie(a,b,c)
#     else:
#         return "podaj poprawny znak"
#
# print("kalkulator",kalk(10,20,30))

# import random
# x = []
# for i in range(11):
#     x.append(random.randint(0,100))
# print("lista losowa: ", x)
#
# najwieksza = x[0]
#
# for i in range(len(x)):
#     if x[i] > najwieksza:
#         najwieksza = x[i]
#         print("aktualnie najwieksza: ", najwieksza)
#
# print("najwieksza wartosc nasza: ",najwieksza)
# print("Najwieksza z funkcji wbudowanej: ", max(x))
#
# def znajdz_max(lista):
#     najwieksza = lista[0]
#     for i in range(len(lista)):
#         if lista[i] = najwieksza:
#             najwieksza = lista[i]
#
#         return najwieksza
# print("najwieksza wartosc naszej funkcji: ",znajdz_max(x))

# ZADANIE 1

# def is_even(x):
#     return x%2==0
# print(is_even(5)) # wynik false
# print(is_even(8)) # wynik true
#
# x = 10 # wynik parzysta
# if is_even(x):
#     print("parzysta")
# else:
#     print("nieparzysta")

# ZADANIE 2
# def introduce(imie, wiek=100):
#     return f"Cześć, mam na imię {imie} i mam {wiek} lat"
# print(introduce("bartek",15))
# print(introduce("damian",))

# ZADANIE 3
# def is_prime(liczba):
#     if liczba<=1:
#         return false
#     for i in range(2,liczba):
#         if liczba%i==0:
#             return False
#
#     return True
# print(is_prime(11))
# print(is_prime(12))

# ZADANIE 4
def calculate_grade(wynik):
    if wynik < 0 or wynik > 100:
        return "wynik musi byc z zakresu od 0 do 100"
    if wynik >= 90:
        return "A"
    elif wynik >= 80 and wynik < 90:
        return "B"
    elif wynik >= 70 and wynik < 80:
        return "C"
    elif wynik >= 60 and wynik < 70:
        return "C"
    elif wynik < 60:
        return "F"

def analyze_grades(wyniki):
    counts = {"A": 0,"B": 0,"C": 0,"D": 0,"E": 0,"F": 0}
    for wynik in wyniki:
        grade = calculate_grade(wynik)
        counts[grade] += 1
    print("oceny: ")
    for grade,count in counts.items():
        print(f"{grade}: {count}")

wyniki = [90,80,42,15,74,52,74,100,51]
analyze_grades(wyniki)





