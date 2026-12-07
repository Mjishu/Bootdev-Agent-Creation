from pkg.calculator import Calculator

calc = Calculator()
expr = "3 + 7 * 2"
result = calc.evaluate(expr)
print(f"{expr} = {result}")
