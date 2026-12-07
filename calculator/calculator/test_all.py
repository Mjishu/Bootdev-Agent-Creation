from pkg.calculator import Calculator

calc = Calculator()

# Test the reported bug
expr1 = "3 + 7 * 2"
result1 = calc.evaluate(expr1)
print(f"{expr1} = {result1} (expected: 17)")

# More tests with correct precedence
expr2 = "3 * 7 + 2"
result2 = calc.evaluate(expr2)
print(f"{expr2} = {result2} (expected: 23)")

expr3 = "10 - 2 * 3"
result3 = calc.evaluate(expr3)
print(f"{expr3} = {result3} (expected: 4)")

expr4 = "8 / 2 + 3"
result4 = calc.evaluate(expr4)
print(f"{expr4} = {result4} (expected: 7)")

expr5 = "2 * 3 + 4 * 5"
result5 = calc.evaluate(expr5)
print(f"{expr5} = {result5} (expected: 26)")

# Left-to-right (no precedence) would give:
# (3+7)*2 = 20, (3*7)+2 = 23, (10-2)*3 = 24, (8/2)+3 = 7, (2*3)+(4*5) = 26
print("\n-- Comparison with left-to-right evaluation --")
print("(3+7)*2 = 20 would be incorrect with proper precedence")
