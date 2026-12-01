"""
Program to help with RSA homework.\n
Author: Esther Arimoro
"""
import math
import crypt_utils


def encrypt(x, n, e):
    return pow(x, e, n)

def generate_codebook(n, e):
    """
    Generate a codebook using a given public key.
    """
    codebook = {}
    for i in range(ord("A"), ord("Z")+1):
        codebook[encrypt(i, n, e)] = chr(i)
    return codebook

def decrypt_codebook(ciphertext, codebook):
    """
    Use a codebook to decrypt ciphertext.
    
    Args:
        ciphertext (list<int>): A ciphertext message in the form of a list of integers.
    """
    plaintext = ""
    for ctxt in ciphertext:
        if ctxt in codebook:
            plaintext += codebook[ctxt] 
    return plaintext
    
def codebook_attack(n, e, ciphertext):
    codebook = generate_codebook(n, e)
    for ctxt in codebook:
        print(f"{ctxt} = {codebook[ctxt]}")
    
    plaintext = decrypt_codebook(ciphertext, codebook)
    print(plaintext)


def rsa_129(y):
    """
    decrypt some ciphertext using the rsa-129 challenge public key and e
    
    Args:
        y (int): The ciphertext to decrypt.
    """
    # multiply p and q to get n
    p = 3490529510847650949147849619903898133417764638493387843990820577
    q = 32769132993266709549961988190834461413177642967992942539798288533
    n = p * q
    given_n = 114381625757888867669235779976146612010218296721242362562561842_935706935245733897830597123563958705058989075147599290026879543541
    print(f"n = n?: {n == given_n}")
    
    totient_n = (p - 1) * (q - 1)
    print(f"n = {n}\n")
    print(f"totient(n) = {totient_n}\n")
    
    e = 9007
    d = crypt_utils.eea(e, totient_n)[0]
    print(f"d = {d}\n")
    
    # decrypt the text using the above values
    x = pow(y, d, n)
    # x = y ** d % n
    print(f"x = {x}\n")
    
    # decode the message using the encoding scheme
    str_x = str(x)
    if len(str_x) % 2 == 1:
        str_x = "0" + str_x
    print(f"str_x = {str_x}\n")
    
    scheme = get_rsa_encoding_scheme()
    msg = ""
    letter = ""
    for i in range(len(str_x)):
        letter += str_x[i]
        try:
            if len(letter) == 2:
                msg += scheme[letter]
                letter = ""
        except KeyError:
            letter = ""
            msg += "-"
    print(msg)
    return msg

def get_rsa_encoding_scheme():
    scheme = {"00":" "}
    for i in range(1, 27):
        if i < 10:
            scheme[f"0{i}"] = chr(i + 96)
        else:
            scheme[f"{i}"] = chr(i + 96)
    return scheme
 
def main():
    # n = 3763
    # e = 11
    # ciphertext = [2912, 2929, 3368, 153, 3222, 3335, 153, 1222]
    # codebook_attack(n, e, ciphertext)
    
    y = 2410223004790849292133456168367782277237936449790542632627404862_7460349574761254064237656827652272780749547791945400229075831407
    rsa_129(y)
    
    print(crypt_utils.euclidean_algorithm(31, 5))
    print(crypt_utils.eea(31, 5))
    print(crypt_utils.find_inverse(5, 31))
    
if __name__ == "__main__":
    main()