T = int(input())

for test_case in range(T):
    num = int(input())
    if num == 1:
        print('0')
    elif (num % 2) == 1:
        print('4'+('8')*(num // 2))
    else:
        print(('8')*(num // 2))