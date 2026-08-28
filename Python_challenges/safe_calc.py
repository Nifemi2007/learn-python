def safe_calculator(a, operator, b):
    operatorList = ["+", "-", "*", "/", "%", "**"]

    
    if (operator == "/" or operator == "%") and b==0:
        return "Cannot divide by zero"
    elif operator in operatorList:
        match operator:
            case "+":
                return a + b
        print(operator)
    else:
        return "Invalid operator"
    
    
    # else:
    #     result = a + operator + b
    #     return round(result)

print(safe_calculator(5,"+",3))
