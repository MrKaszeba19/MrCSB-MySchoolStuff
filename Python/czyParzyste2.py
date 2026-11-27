#N = 20
#N = 1_000_000
N = 100_000_000
#N = 2147483647

print('def isEven(n):')
print(f'    if n % 2 == {-N}:')
print('        return True')
print(f'    elif n % 2 == {-N+1}:')
print('        return False')

for i in range(-N+2, N, 2):
    print(f'    elif n % 2 == {i}:')
    print('        return True')
    print(f'    elif n % 2 == {i+1}:')
    print('        return False')

print(f'    elif n % 2 == {N}:')
print('        return False')
print(f'    else:')
print('        return False')

print()
print('print(isEven(int(input("Podaj liczbe: "))))')