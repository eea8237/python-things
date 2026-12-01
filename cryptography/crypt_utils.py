"""
General math functions for cryptography.\n
Author: Esther Arimoro
"""
import math

def find_inverse(number, modulus):
    """
    Find the (smallest) multiplicative inverse of a number with a given modulus.
    """
    # update this to use EEA probably
    for i in range(modulus):
        if (number * i) % modulus == 1:
            return i
    return -1 # inverse wasn't found


def euclidean_algorithm(number, modulus, debug=False):
    """
    Find the (smallest) multiplicative inverse of a number with a given modulus.
    """
    # initialize
    a = number
    b = modulus
    quotients = []
    while b > 0:
        q = a // b
        r = a % b
        if debug: print(f"a={a}, b={b}, q={q}, r={r}")
        a = b
        b = r
        quotients.append(q)
    if debug: print(f"a={a}, b={b}, q={q}, r={r}")
    return a, b, quotients

def eea(number, modulus, debug=False):
    """
    Find the (smallest) multiplicative inverse of a number with a given modulus.
    """
    # initialize
    x_prime, y_prime, quotients = euclidean_algorithm(number, modulus, debug)
    
    if debug: print(quotients)
    line = len(quotients) - 1
    x = y_prime
    y = x_prime - y_prime * quotients[line]
    
    while line >= 0:
        
        if debug: print(f"x={x}, y={y}, x'={x_prime}, y'={y_prime}")
        old_x = x
        old_y = y
        
        x = y_prime
        if debug: print(f"{line}: {quotients[line]}")
        y = x_prime - y_prime * quotients[line]
        x_prime = old_x
        y_prime = old_y
        line -= 1
        
    if debug: print(f"x={x}, y={y}, x'={x_prime}, y'={y_prime}")
    return x % modulus, y % number