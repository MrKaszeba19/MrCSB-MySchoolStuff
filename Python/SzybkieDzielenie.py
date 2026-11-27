import random
import re
import time

class AppSettings:
    Exercises   = 10
    Timed       = 'y'
    ShowAnswers = True
    Negatives   = False
    Operations  = '*/'
    maxFactor1  = 10
    maxFactor2  = 10
    maxDividend = 100
    maxDivisor  = 10


def printOperation(i, a, b, sign):
    #print(f"{i}: \t{a} "+sign+f" {b} = ", end='')
    if (a < 0):
        print(f"{i}: \t({a}) ", end='')
    else:
        print(f"{i}: \t{a} ", end='')
    print(sign, end='')
    if (b < 0):
        print(f" ({b}) = ", end='')
    else:
        print(f" {b} = ", end='')

def isIntegerStr(x):
    try:
        x = int(x)
        return True
    except ValueError:
        return False

def promptInt(question):
    res = ''
    while True:
        print(question, end='')
        res = input()
        if isIntegerStr(res):
            res = int(res)
            break
    return res

def promptPosInt(question):
    res = ''
    while True:
        print(question, end='')
        res = input()
        if isIntegerStr(res) & (int(res) > 0):
            res = int(res)
            break
    return res

def promptRegExp(question, regexp):
    res = ''
    while True:
        print(question, end='')
        res = input()
        if re.compile(regexp).match(res):
            break
    return res

def test(sets):    
    result = 0
    for i in range(sets.Exercises):
        los = random.choice(sets.Operations)
        match los:
            case '*':
                if sets.Negatives:
                    a = random.randint(-sets.maxFactor1, sets.maxFactor1)
                    b = random.randint(-sets.maxFactor2, sets.maxFactor2)
                else:
                    a = random.randint(0, sets.maxFactor1)
                    b = random.randint(0, sets.maxFactor2)
                num1 = a
                num2 = b
                num3 = a*b
            case '/':
                # todo: to improve
                if sets.Negatives:
                    a = 0
                    b = 0
                    while (b == 0):
                        b = random.randint(-sets.maxDivisor, sets.maxDivisor)
                    while (a == 0):
                        a = random.randint(-sets.maxDividend, sets.maxDividend)
                    
                else:
                    a = random.randint(0, sets.maxDividend)
                    b = 0
                    while (b == 0) or (a % b != 0):
                        b = random.randint(0, sets.maxDivisor)
                num1 = a
                num2 = b
                num3 = a//b
            case other:
                pass

        try:
            printOperation(i+1, num1, num2, los)
            guess = int(input())
            if (guess == num3):
                if (sets.ShowAnswers):
                    print('Dobrze!')
                result += 1
            else:
                if (sets.ShowAnswers):
                    print(f"Poprawny wynik to {num3}.")
        except ValueError:
            if (sets.ShowAnswers):
                print(f"To nie jest liczba. Poprawny wynik to {num3}.")
    return result

# ------------------------------------------------------------------------------------
# ustalenie warunków testu
sets = AppSettings()
sets.Exercises   = promptPosInt("Podaj liczbę ćwiczeń:             ")
sets.Timed       = promptRegExp("Czy mierzyć czas? [yn]:           ", r'^[yn]$')
answers          = promptRegExp("Czy pokazywać odpowiedzi? [yn]:   ", r'^[yn]$')
negatives        = promptRegExp("Czy mają być liczby ujemne? [yn]: ", r'^[yn]$')
sets.Operations  = promptRegExp("Podaj listę instrukcji [*/]:      ", r'^[\*\/]+$')

if ('*' in sets.Operations):
    sets.maxFactor1  = promptPosInt("Podaj maksymalny czynnik mnożenia 1: ")
    sets.maxFactor2  = promptPosInt("Podaj maksymalny czynnik mnożenia 2: ")
if ('/' in sets.Operations):
    sets.maxDividend = promptPosInt("Podaj maksymalną dzielną:            ")
    sets.maxDivisor  = promptPosInt("Podaj maksymalny dzielnik:           ")

if (negatives == 'y'):
    sets.Negatives = True
else:
    sets.Negatives = False

if (answers == 'y'):
    sets.ShowAnswers = True
else:
    sets.ShowAnswers = False


print()

# mechanizm testowy
if (sets.Timed == 'y'):
    tm = time.perf_counter()
# todo: mnozenie i dzielenie
result = test(sets)
if (sets.Timed == 'y'):
    tm = time.perf_counter() - tm

print()

# napisz wynik
print(f"Wynik: {result}/{sets.Exercises} = {result/sets.Exercises*100}%")
if (sets.Timed == 'y'):
    print(f"Czas:  {round(tm,3)} s")
if (result == sets.Exercises):
    print("Bezbłędnie! Brawo! :D")
