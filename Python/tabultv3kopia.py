import random
import re
import time

class AppSettings:
    Exercises   = 10
    Timed       = 'y'
    ShowAnswers = True
    Negatives   = False
    PosResults  = False
    Operations  = '+-*/'
    MaxSumItem  = 100
    MaxFactor1  = 10
    MaxFactor2  = 10
    MaxDivRes   = 10
    MaxDivisor  = 10
    DecPlaces   = 0
    

def printOperation(i, a, b, sign, digits, factor):
    #print(f"{i}: \t{a} "+sign+f" {b} = ", end='')
    if (a < 0):
        print(f"{i}: \t({round(a*1.0/factor, digits)}) ", end='')
    else:
        print(f"{i}: \t{round(a*1.0/factor, digits)} ", end='')
    print(sign, end='')
    if (b < 0):
        print(f" ({round(b*1.0/factor, digits)}) = ", end='')
    else:
        print(f" {round(b*1.0/factor, digits)} = ", end='')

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

def promptNatural(question):
    res = ''
    while True:
        print(question, end='')
        res = input()
        if isIntegerStr(res) & (int(res) >= 0):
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
        decdigits = random.randint(0, sets.DecPlaces)
        decFactor = 10 ** decdigits
        los = random.choice(sets.Operations)
        match los:
            case '+':
                if sets.Negatives:
                    a = random.randint(-sets.MaxSumItem * decFactor, sets.MaxSumItem * decFactor)
                    b = random.randint(-sets.MaxSumItem * decFactor, sets.MaxSumItem * decFactor)
                else:
                    a = random.randint(0, sets.MaxSumItem * decFactor)
                    b = random.randint(0, sets.MaxSumItem * decFactor)
                num1 = a
                num2 = b
                num3 = a+b
            case '-':
                if sets.Negatives:
                    a = random.randint(-sets.MaxSumItem * decFactor, sets.MaxSumItem * decFactor)
                    b = random.randint(-sets.MaxSumItem * decFactor, sets.MaxSumItem * decFactor)
                else:
                    a = random.randint(0, sets.MaxSumItem)
                    b = a+1
                    while (sets.PosResults) and (b > a):
                        b = random.randint(0, sets.MaxSumItem)
                num1 = a
                num2 = b
                num3 = a-b
            case '*':
                if sets.Negatives:
                    a = random.randint(-sets.MaxFactor1 * decFactor, sets.MaxFactor1 * decFactor)
                    b = random.randint(-sets.MaxFactor2 * decFactor, sets.MaxFactor2 * decFactor)
                else:
                    a = random.randint(0, sets.MaxFactor1 * decFactor)
                    b = random.randint(0, sets.MaxFactor2 * decFactor)
                num1 = a
                num2 = b
                num3 = a*b
            case '/':
                if sets.Negatives:
                    a = random.randint(-sets.MaxDivRes, sets.MaxDivRes) 
                    b = 0
                    while (b == 0):
                        b = random.randint(-sets.MaxDivisor, sets.MaxDivisor)                      
                else:
                    a = random.randint(0, sets.MaxDivRes) 
                    b = 0
                    while (b == 0):
                        b = random.randint(0, sets.maxDivisor)  
                num1 = a*b
                num2 = b
                num3 = a
            case other:
                pass

        try:
            printOperation(i+1, num1, num2, los, decdigits, decFactor)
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
sets.Exercises   = promptPosInt("Podaj liczbę ćwiczeń:                       ")
sets.Timed       = promptRegExp("Czy mierzyć czas? [yn]:                      ", r'^[yn]$')
sets.ShowAnswers = True if promptRegExp("Czy pokazywać odpowiedzi? [yn]:              ", r'^[yn]$') == 'y' else False
negatives        = promptRegExp("Czy mają być liczby ujemne? [ynN]:           ", r'^[ynN]$')
sets.DecPlaces   = promptNatural("Podaj maksymalną liczbę miejsc po przecinku: ")
sets.Operations  = promptRegExp("Podaj listę instrukcji [+-*/]:               ", r'^[\+\-\*\/]+$')

if ('+' in sets.Operations) or ('-' in sets.Operations):
    sets.MaxSumItem  = promptPosInt("Podaj maksymalny składnik:                   ")
if ('*' in sets.Operations):
    sets.MaxFactor1  = promptPosInt("Podaj maksymalny czynnik mnożenia 1:         ")
    sets.MaxFactor2  = promptPosInt("Podaj maksymalny czynnik mnożenia 2:         ")
if ('/' in sets.Operations):
    sets.MaxDivRes   = promptPosInt("Podaj maksymalny iloraz:                     ")
    sets.MaxDivisor  = promptPosInt("Podaj maksymalny dzielnik:                   ")

match negatives:
    case 'y':
        sets.Negatives = True
        sets.PosResults = False
    case 'n':
        sets.Negatives = False
        sets.PosResults = False
    case 'N':
        sets.Negatives = False
        sets.PosResults = True
    case other:
        pass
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
