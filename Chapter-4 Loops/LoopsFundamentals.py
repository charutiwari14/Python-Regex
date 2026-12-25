
#NUMBER GUESSING GAME
print("--- NUMBER GUESSING GAME ---")
secret_number=27
attempts=5

while attempts > 0:
    guess = int(input("Guess a number between 1 and 50: "))

    if guess==secret_number:
        print("Congratulations! Correct guess.")
        break
    elif guess>secret_number:
        print("Too high!")
    else:
        print("Too low!")

    attempts=attempts-1
    print("Attempts remaining:",attempts)

if attempts==0 and guess!=secret_number:
    print("Game over! Number was:",secret_number)


# 2. MULTIPLICATION TABLE GENERATOR

print("--- MULTIPLICATION TABLE ---")

num = int(input("Enter a number:"))

for x in range(1, 11):
    print(num,"x",x,"=",num*x)


# 3. SUM OF NATURAL NUMBERS

print("--- SUM OF NATURAL NUMBERS ---")

num=int(input("Enter a number: "))
total=0
x=1

while x<=num:
    total=total+x
    x=x+1

print("Sum:",total)


# 4. FACTORIAL CALCULATOR

print("--- FACTORIAL CALCULATOR ---")

num=int(input("Enter a number:"))
factorial=1

for x in range(1,num + 1):
    factorial=factorial * x

print("Factorial:",factorial)


# 5. EVEN AND ODD NUMBER COUNTER

print("--- EVEN AND ODD COUNTER ---")

even_count=0
odd_count=0

for x in range(1, 21):
    if x%2==0:
        even_count=even_count+1
    else:
        odd_count=odd_count+1

print("Even numbers:",even_count)
print("Odd numbers:",odd_count)


# 6. SIMPLE ATM SIMULATOR

print("--- ATM SIMULATOR ---")
balance=5000
while True:
    print("----- ATM MENU -----")
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Exit")

    choice=int(input("Enter your choice: "))

    if choice==1:
        print("Your balance is:", balance)

    elif choice==2:
        amount=int(input("Enter deposit amount: "))

        if amount>0:
            balance=balance+amount
            print("Money deposited successfully!")
        else:
            print("Enter a valid amount.")

    elif choice==3:
        amount = int(input("Enter withdrawal amount: "))

        if amount>0 and amount<=balance:
            balance=balance-amount
            print("Please collect your money.")
        else:
            print("Invalid amount or insufficient balance!")

    elif choice==4:
        print("Thank you for using our ATM!")
        break

    else:
        print("Invalid choice!")
