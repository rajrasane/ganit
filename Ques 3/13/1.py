# Function to check Euler Circuit
def euler_circuit(degrees):
    return all(d % 2 == 0 for d in degrees)


# Example: degrees of vertices
degrees = [3, 3, 3, 5]

# Output
print("Euler Circuit exists:", euler_circuit(degrees))