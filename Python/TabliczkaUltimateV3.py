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
    
def truncate(n, digits):
    f = 10 ** digits
    #res = int(n * f) / f
    res = round(n * f) / f
    if (res == int(res)):
        res = int(res)
    return res

def printIntOperation(i, a, b, sign):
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

def printFloatOperationSumSubMul(i, a, b, sign, digits, factor):
    #print(f"{i}: \t{a} "+sign+f" {b} = ", end='')
    x1 = truncate(a*1.0/factor, digits)
    x2 = truncate(b*1.0/factor, digits)
    if (a < 0):
        print(f"{i}: \t({x1}) ", end='')
    else:
        print(f"{i}: \t{x1} ", end='')
    print(sign, end='')
    if (b < 0):
        print(f" ({x2}) = ", end='')
    else:
        print(f" {x2} = ", end='')

def printFloatOperationDiv(i, a, b, sign, digits, factor):
    x1 = truncate(a*1.0/(factor*factor), 2*digits)
    x2 = truncate(b*1.0/factor, digits)
    if (a < 0):
        print(f"{i}: \t({x1}) ", end='')
    else:
        print(f"{i}: \t{x1} ", end='')
    print(sign, end='')
    if (b < 0):
        print(f" ({x2}) = ", end='')
    else:
        print(f" {x2} = ", end='')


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
        # to improve digits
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
                printFloatOperationSumSubMul(i+1, num1, num2, los, decdigits, decFactor)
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
                printFloatOperationSumSubMul(i+1, num1, num2, los, decdigits, decFactor)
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
                printFloatOperationSumSubMul(i+1, num1, num2, los, decdigits, decFactor)
                decFactor = decFactor*decFactor
                decdigits = decdigits*2
            case '/':
                if sets.Negatives:
                    a = random.randint(-sets.MaxDivRes * decFactor, sets.MaxDivRes * decFactor) 
                    b = 0
                    while (b == 0):
                        b = random.randint(-sets.MaxDivisor, sets.MaxDivisor)                      
                else:
                    a = random.randint(0, sets.MaxDivRes * decFactor) 
                    b = 0
                    while (b == 0):
                        b = random.randint(0, sets.MaxDivisor)  
                num1 = a*b
                num2 = b
                num3 = a
                printFloatOperationDiv(i+1, num1, num2, los, decdigits, decFactor)
            case other:
                pass

        try:
            #printFloatOperationSumSub(i+1, num1, num2, los, decdigits, decFactor)
            guess = float(input())
            if (int(guess * decFactor) == int(num3)):
                if (sets.ShowAnswers):
                    print('Dobrze!')
                result += 1
            else:
                if (sets.ShowAnswers):
                    print(f"Poprawny wynik to {truncate(num3*1.0/decFactor, decdigits)}.")
        except ValueError:
            if (sets.ShowAnswers):
                print(f"To nie jest liczba. Poprawny wynik to {truncate(num3*1.0/decFactor, decdigits)}.")
    return result

# ------------------------------------------------------------------------------------
# ustalenie warunków testu
sets = AppSettings()
sets.Exercises   = promptPosInt("Podaj liczbę ćwiczeń:                        ")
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
