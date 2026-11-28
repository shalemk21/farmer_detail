
import sys
def farmer_details(name,quantity,price,total,company,produces):
    return f"Company Name:{company}\nFarmer Name:{name}\nQuantity of milk(in litres):{quantity}\nCompany Produces:{produces} of milk\nPrice(per litre):{price}\n Total Price:{total}\n"


if __name__=="__main__":
    print("Enter Name of Farmer:")
    name=sys.argv[1]
    print("Enter quantity of milk:")
    quantity=sys.argv[2]
    print("Enter Price per litre:")
    price=sys.argv[3]
    print("Enter company name:")
    company=sys.argv[4]
    print("Enter Quantity of milk The diary produces")
    produces=sys.argv[5]

    total=float(price) * float(quantity)
    print("---DAIRY DETAILS---")
    print(farmer_details(name,quantity,price,total,company,produces))