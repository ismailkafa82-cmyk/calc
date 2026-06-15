operator = input('enter an operator (+-*/)')
no1 = float(input ('enter 1st number>>'))
no2 = float(input('enter 2nd number>>'))

if operator == '+':
    result = no1 + no2
    print(result)
elif operator == '-':
    result = no1 - no2
    print(result)
elif operator == '*':
    result = no1 * no2
    print(result)
elif operator == '/':
    if no2 == 0:
        print('math error')
    else:
        result = no1 / no2
        print(result)
else:
    print('operator is not valid')