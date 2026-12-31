from tracker import Tracker

class Main:
    def __init__(self):
        self.tracker = Tracker()
        
    def main(self):
        print("=== CLI EXPENSE TRACKER SYSTEM ===")
        print("1. Add Item")
        print("2. Show Item")
        print("3. Delete Item")


    def new_item(self):
        try:
            item_name = input("Item Name: ").strip()
            price = int(input("Price: "))
            category = input("Category (F, D, MSC): ").strip().upper()

            if price <= 0:
                print("Invalid! Price must not be negative")

            if category not in ("F", "D", "MSC"):
                print("Invalid! Only F, D, and MSC is allowed.")

            print(self.tracker.add_item(item_name, price, category))

        except ValueError:
            print("Invalid price! Only digits are allowed.")

    def show_item(self):
        print(self.tracker.show_items())

    def delete_item(self):
        print(self.tracker.show_items())



if __name__ == "__main__":
    app = Main()
    app.main()
    app.new_item()
    app.show_item()
    app.delete_item()

            

        
        


        

            

        




