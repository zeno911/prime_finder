from sympy import primerange


def genarate_prime_list(n):
        
       prime_list = list(primerange(1, n))
       return prime_list

continous = True

print(genarate_prime_list(10))

while continous:

    user_in = int(input("Enter a positive intiger 'N'"))

    if user_in <=1:
        print("invalid input, Please enter a positive intiger")

    else:
        numbers = genarate_prime_list(user_in)

        prime = True

        for p in numbers:
            if user_in % p == 0:
                prime = False
            

        if prime:
            print(f"\t \n the number {user_in} is a prime \t\n")
        else:
            print(f"\t \n the number {user_in} is a not prime !!!!! \t \n")






    continuee = input("do you want to check another number (y/n)")

    if continuee == "n":
        continous = False






