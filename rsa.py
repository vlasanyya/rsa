import random
import math

def is_prime(n, k=5):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False
    
    # Miller-Rabin
    r, s = 0, n - 1
    while s % 2 == 0:
        s //= 2
        r += 1
    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, s, n)
        if x == 1 or x == n - 1: continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else:
            return False
    return True

def generate_prime(bits=10):
    while True:
        p = random.getrandbits(bits)
        p |= 1  # нечётное
        if is_prime(p):
            return p

def mod_inverse(a, m):
    m0, x0, x1 = m, 0, 1
    if m == 1: return 0
    while a > 1:
        q = a // m
        m, a = a % m, m
        x0, x1 = x1 - q * x0, x0
    return x1 + m0 if x1 < 0 else x1

def generate_keys(bits=10):
    p = generate_prime(bits)
    q = generate_prime(bits)
    while p == q:
        q = generate_prime(bits)
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    if math.gcd(e, phi) != 1:
        e = 3
    d = mod_inverse(e, phi)
    return (e, n), (d, n), p, q

def encrypt(text, public_key):
    e, n = public_key
    return [pow(ord(c), e, n) for c in text]

def decrypt(cipher, private_key):
    d, n = private_key
    return ''.join(chr(pow(c, d, n)) for c in cipher)

def main():
    print("Симулятор RSA (демонстрация)")
    print("ВНИМАНИЕ: Используются малые числа для наглядности!")
    
    bits = 10
    public, private, p, q = generate_keys(bits)
    
    print(f"\nПростые числа: p = {p}, q = {q}")
    print(f"n = p * q = {p*q}")
    print(f"Открытый ключ (e, n): {public}")
    print(f"Закрытый ключ (d, n): {private}")
    
    text = input("\nВведите текст (до 3 символов): ").strip()
    if len(text) > 3:
        print("Слишком длинный текст для демо.")
        return
    
    cipher = encrypt(text, public)
    decrypted = decrypt(cipher, private)
    
    print(f"\nОригинал: {text}")
    print(f"Шифротекст: {cipher}")
    print(f"Расшифровано: {decrypted}")

if __name__ == "__main__":
    main()
