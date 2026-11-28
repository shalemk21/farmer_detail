
import sys
def farmer_details(name,quantity,price,total):
    return f"Farmer Name:{name}\nQuantity of milk(in litres):{quantity}\nPrice(per litre):{price}\n Total Price:{total}"


if __name__=="__main__":
    print("Enter Name of Farmer:")
    name=sys.argv[1]
    print("Enter quantity of milk:")
    quantity=sys.argv[2]
    print("Enter Price per litre:")
    price=sys.argv[3]

    total=float(price)*float(quantity)

    print(farmer_details(name,quantity,price,total))