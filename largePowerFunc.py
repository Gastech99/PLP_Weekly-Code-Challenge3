def large_power(base, exponent):
    # Calculate base raised to exponent
    result = base ** exponent
    
    # Return True if greater than 5000, else False
    if result > 5000:
        return True
    else:
        return False
print(large_power(10, 4))
print(large_power(5, 4))