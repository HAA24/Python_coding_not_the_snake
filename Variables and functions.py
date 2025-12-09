# global variable
# variable = 1
#
#
#
#
# def test(x):
#     print(variable)
#
# test(variable)


def test2(num1, num2):
    variable2 = num1 + num2
    return variable2


number1 = float(input("Input number1"))
number2 = float(input("Input number2"))
vrbl = test2(number1, number2)
print(vrbl)
