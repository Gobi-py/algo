print(5 > 3)
print(10 == 20)
print("hello" != "world")     #true false statements

print("i" in "india")  # for string finding


a = 100           #if else and elif 
b = 105
if a > b:
    print("a > b")
elif a < b:
    print("a is less than b")
else :
    print("Both equal")
    

#import modules
#math
import math
print(math.factorial(5))

#import random
import random
print(random.randint(1,1000))

#import datetime
import datetime
print(datetime.datetime.now())

#loops
while a < b:
    print("Price less than target")
    a = a + 1
print("now a > b and sell it")

#while else
price = [10,12,14,16,18]
index = 0
target_price = 20

while index < len(price):
    if price[index] > target_price: #print(f" ") f is important here
        print(f"Target met at index {index}")   
        break
    index = index + 1
else:
    print("Target unreachable")
print("Search completed")


#for loop
total_price = 0
for i in price:
    total_price += i
avg_price = total_price/len(price)

print("average is ", avg_price)