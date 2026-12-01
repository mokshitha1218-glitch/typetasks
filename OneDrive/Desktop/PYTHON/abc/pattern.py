n = int(input())
prime = n >= 2
divisor = 2
while divisor * divisor <= n and prime:
    if n % divisor == 0:
        prime = False
    divisor += 1
print(prime)
   



   