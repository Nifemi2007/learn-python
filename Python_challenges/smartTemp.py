def smart_temperature(value):
    floatValue = 0
    if (type(value) == str and value.isdigit()):
        floatValue = float(value)  
    elif type(value) == int: 
        floatValue = float(value)  
    else:
        return "Invalid temperature"

    celcius = floatValue
    fahrenheit = ((9 * celcius) / 5) + 32
    status = ""

    if celcius <=0:
        status = "freezing"
    elif celcius > 0 and celcius < 20:
        status = "cold"
    elif celcius >=20 and celcius <= 30:
        status = "warm"
    else:
        status = "hot"
    
    return (f"Celsius: {celcius}\nFahrenheit: {fahrenheit}\nStatus: {status}")
  
    pass


print((smart_temperature(0)))
print(smart_temperature("25"))