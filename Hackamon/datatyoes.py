# conditional
num = 100

while num <= 500:
    # Check if num is prime
    if num > 1:
        i = 2
        is_prime = True
        while i * i <= num:
            if num % i == 0:
                is_prime = False
                break
            i += 1
        if is_prime:
            print(num)
    num += 1