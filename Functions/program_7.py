#Interest Calculator

#5% interest ---> Savings account
#7.5% interest ---> Fixed deposit

def interest(principal, time, rate = 7.5):
    interest = ((principal*rate*time)/100)
    print(interest)

interest(10000, 1)
interest(10000, 2, 5)
interest(10000, 3, rate=5)
interest(time=3, principal=5000)
interest(rate=5, time=2, principal=5000)
interest(10000)