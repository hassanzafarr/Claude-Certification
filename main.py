def greeting(): 
    print("Hello, World!")


def calculate_pi(digits=5):
    """
    Calculate pi to a specified number of decimal digits using the Leibniz formula
    and Machin's formula for better accuracy.
    
    Args:
        digits: Number of decimal places (default: 5)
    
    Returns:
        float: Pi calculated to the specified precision
    """
    # Using Machin's formula: pi/4 = 4*arctan(1/5) - arctan(1/239)
    # This converges much faster than the simple Leibniz formula
    
    def arctan(x, num_terms):
        """Calculate arctan using Taylor series"""
        result = 0
        x_squared = x * x
        x_power = x
        for n in range(num_terms):
            sign = (-1) ** n
            result += sign * x_power / (2 * n + 1)
            x_power *= x_squared
        return result
    
    # Number of terms needed for accuracy (more terms = more precision)
    num_terms = 500
    
    # Machin's formula
    pi = 4 * (4 * arctan(1/5, num_terms) - arctan(1/239, num_terms))
    
    # Round to specified digits
    return round(pi, digits)