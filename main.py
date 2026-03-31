def genarate_prime_list(n):
        
       prime_list = []

       for num in range(2, n):
           is_prime = True
           for i in range(2, int(num ** 1/2) + 1):
               if num % i == 0:
                   is_prime = False
                   break
           if is_prime:
               prime_list.append(num)
       return prime_list

continous = True



while continous:

    user_in = int(input("\n Enter a positive intiger 'N' :   "))

    if user_in <=1:
        print("invalid input, Please enter a positive intiger")

    else:
        numbers = genarate_prime_list(user_in)

        prime = True

        for p in numbers:
            if user_in % p == 0:
                prime = False
            

        if prime:
            print(f"\t \n the number {user_in} is a prime ✅ \t\n")
        else:
            print(f"\t \n the number {user_in} is a not prime ❌ \t \n")



















    continuee = input("do you want to check another number (y/n)")

    if continuee == "n":
        continous = False






