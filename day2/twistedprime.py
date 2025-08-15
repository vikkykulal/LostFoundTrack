def isPrime(number):
    if number==2 or number==3 or number==5 or number==7 or number%2!=0 and number%3!=0 and number%5!=0 and number%7!=0:
        return True
    else:return False

def twistedprime(num):
    rev = int(str(num)[::-1])
    if isPrime(num) and isPrime(rev):
        return 1
    else:return 0
# print(twistedprime(17))