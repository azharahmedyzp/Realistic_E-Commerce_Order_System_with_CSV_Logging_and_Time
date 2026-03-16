import csv
from datetime import datetime

class Order:
    productfile = "products.csv"
    logfile = "log.txt"
    setdiscount = 0.0

    def __init__(self):
        self.items = []

    @staticmethod
    def log(message: str):
        with open(Order.logfile, 'a') as log:
            date = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            log.write(f"[{date}] {message}\n")

    @classmethod
    def logaction(cls, func):
        def wrapper(self, *args, **kwargs):
            result = func(self, *args, **kwargs)
            cls.log(f"Executed {func.__name__}")
            return result
        return wrapper

    @staticmethod
    def isValidProductId(productid):
        productid = str(productid)
        try:
            with open(Order.productfile, 'r') as csvfile:
                reader = csv.reader(csvfile)
                next(reader)
                for row in reader:
                    if row[0] == productid:
                        return True
            Order.log(f"Invalid product ID attempt: {productid}")
            return False
        except FileNotFoundError:
            Order.log("products.csv not found!")
            return False

    @logaction
    def addItemByProductId(self, productid, quantity):
        productid = str(productid)
        if Order.isValidProductId(productid):
            with open(Order.productfile, 'r') as csvfile:
                reader = csv.reader(csvfile)
                next(reader)
                for row in reader:
                    if row[0] == productid:
                        price = float(row[2])
                        self.items.append({
                            'productid': productid,
                            'name': row[1],
                            'quantity': quantity,
                            'price': price
                        })
                        Order.log(f"Added {row[1]} (x{quantity}) - ${price*quantity:.2f}")
                        break
        return self.items

    @logaction
    def calculateTotal(self):
        total = sum(item['quantity'] * item['price'] for item in self.items)
        if Order.setdiscount > 0:
            total = total * (1 - Order.setdiscount / 100)
        Order.log(f"Calculated total after discount ${total:.2f}")
        return total

    @classmethod
    def set_discount(cls, discount_percent):
        cls.setdiscount = discount_percent
        cls.log(f"Discount set to {discount_percent}%")

if __name__ == "__main__":
    with open('products.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'name', 'price'])
        writer.writerow([1, 'Laptop', 1200])
        writer.writerow([2, 'Phone', 800])
        writer.writerow([3, 'Headphones', 150])
        writer.writerow([4, 'Mouse', 40])
        writer.writerow([5, 'Keyboard', 60])
    
    obj = Order()
    obj.addItemByProductId(1, 2)
    print("Total:", obj.calculateTotal())
    Order.set_discount(10)
    print("After discount:", obj.calculateTotal())
