name=input("pleas write your name: ")
if name == " ":
    print(" please try again")
    name=None
    name=input("pleas write your name: ")

product=input("please write the product name: ")
if product== " ":
    print(" please try again")
    product=None
    product=input("please write the product name: ")
price= int(input( f"please write the {product} price: "))
if price<0:
    print( f"the {price} is lees than 0 please try again: ")
    price = None
    price= int(input( f"please write the {product} price: "))

quantity=int(input( f"how many products do you bought?: "))
if quantity<0:
    print(f"{quantity} is lees than 0 please try again: ")
    quantity=None
    quantity=int(input( f"how many products do you bought?: "))

program= input( f"hi, {name} you can say your program: ")
if program != "vip":
     
    print("you are a regular client")
    program == "regular"

subtotal=price*quantity
taxes= subtotal*0.19
total=subtotal+taxes

if subtotal>=50000:
    discunt=subtotal*0.05
    print("\n")
    print( f"hi, {name} thanks for you bought")
    print( f"your sub total is than {subtotal}")
    print( f"your total price to pay is {subtotal-discunt}")
    print( f"the total plus taxes is {total}")
    print("thanks :)")
            
elif program == "vip" and subtotal>=50000:
    
    discunt=subtotal*0.1
    print("\n")
    print( f"hi, {name} your are {program} client, thanks for you bought")
    print( f"your sub total is than {subtotal}")
    print( f"your total price to pay is {subtotal-discunt}")
    print( f"the total plus taxes is {total}")
    print("thanks :)")
elif program == "vip" and subtotal>=200000:
    
    discunt=subtotal*0.15
    print("\n")
    print( f"hi, {name} your are {program} client, thanks for you bought")
    print( f"your sub total is than {subtotal}")
    print( f"your total price to pay is {subtotal-discunt}")
    print( f"the total plus taxes is {total}")
    print("thanks :)")
   
elif program == "regular":
    print("\n")
    print( f"hi, {name} your are {program} client, thanks for you bought")
    print( f"your total is than {subtotal}")
    print( f"the total plus taxes is {total}")

    print("thanks :)")  

if total>=50000:
    print("\n")
    print(f" thanks for your purchase {name}")
    print(f"type of client {program}")
    print("type of purchase: littel purchase")
elif 50000<total>=150000:
    print("\n")
    print(f" thanks for your purchase {name}")
    print(f"type of client {program}")
    print("type of purchase: middle purchase")
elif total>150000:
    print("\n")
    print(f" thanks for your purchase {name}")
    print(f"type of client {program}")
    print("type of purchase: big purchase")