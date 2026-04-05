def calculate_circumference(radius):
    """
    Calculate the circumference of a circle given its radius.
    This version does NOT use math.pi
    
    Args:
        radius (float): The radius of the circle
    
    Returns:
        float: The circumference of the circle
    """
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    
    # Using 22/7 as approximation for π
    PI = 22 / 7
    
    # Formula: C = 2 * π * r
    circumference = 2 * PI * radius
    return circumference


# Example usage
if __name__ == "__main__":
    print("=== Circle Circumference Calculator (without math.pi) ===\n")
    
    try:
        r = float(input("Enter the radius of the circle: "))
        
        result = calculate_circumference(r)
        
        print(f"\nRadius          : {r}")
        print(f"Circumference   : {result:.4f}")
        print(f"Using π ≈ 22/7  : {result:.4f}")
        
    except ValueError as e:
        if "negative" in str(e).lower():
            print("Error:", e)
        else:
            print("Error: Please enter a valid number for the radius.")