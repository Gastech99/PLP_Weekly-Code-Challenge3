def large_power(base, exponent):
    # Calculer la puissance
    result = base ** exponent

    # Tester si le résultat est > 5000
    if result > 5000:
        return True
    else:
        return False


# Exemples de test
print(large_power(2, 13))
print(large_power(3, 5))
print(large_power(10, 4))
