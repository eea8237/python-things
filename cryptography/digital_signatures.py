"""
Module for digital signatures.\n
Author: Esther Arimoro
"""

def validate_rsa(x, sig, e, n):
    """
    Use the RSA digital signature algorithm to determine if a signature is valid.
    """
    x_prime = pow(sig, e, n)
    print(f"x prime: {x_prime}, x: {x}")
    print(f"valid?: {x_prime == x}")
    return x_prime, x_prime == x
    
# e = 131
# n = 9797
# validate_rsa(123, 6292, e, n)
# validate_rsa(4333, 4768, e, n)
# validate_rsa(4333, 1424, e, n)

def generate_dsa(p, q, alpha, d):
    """
    Use the digital signature algorithm to generate a digital signature.
    """
    