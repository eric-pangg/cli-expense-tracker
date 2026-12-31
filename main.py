from tracker import Tracker

class Main:
    def __init__(self):
        self.tracker = Tracker()
        
    def main(self):
        print("=== CLI EXPENSE TRACKER SYSTEM ===")
        print("1. Add Item")
        print("2. Show Item")
        print("3. Delete Item")
        print("4. Filter & Show Item")


    def new_item(self):
        try:
            item_name = input("Item Name: ").strip()
            price = int(input("Price: "))
            category = input("Category (F, D, MSC): ").strip().upper()

            if price < 0:
                print("Invalid! Price must not be negative")

            if category not in ("F", "D", "MSC"):
                print("Invalid! Only F, D, and MSC is allowed.")

            print(self.tracker.add_item(item_name, price, category))

        except ValueError:
            print("Invalid price! Only digits are allowed.")

    def show_item(self):
        print(self.tracker.show_items())
        print(self.tracker.show_total())

    def delete_item(self):
        self.tracker.empty_check()
        self.show_item()
        try:
            del_id = int(input("Which item do you wish to delete? ID > "))
        except ValueError:
            print("Invalid choice! only digits are allowed.")
        
        del_idx = del_id - 1 # we want an index, user choose in id, which is 1 larger.

        if del_idx > len(self.tracker.expense_list): # if desired idx is bigger than the length, it doesnt exist.
            print(f"Id {del_id} does not exist.") 

        print(self.tracker.del_items(del_idx))

    def filter_item(self):
        self.tracker.empty_check()
        choice = input("Which 'category' do you want to see? (F, D, MSC) > ").strip().upper()
        if choice not in ("F", "D", "MSC"):
            print("Invalid! Only F, D, and MSC is allowed!")

        text, total_filtered = self.tracker.show_filtered_items(choice)
        print(text)
        print(f"Total price for this category: {total_filtered}")




if __name__ == "__main__":
    app = Main()
    app.main()
    app.new_item()
    app.filter_item()
    app.show_total()

            

        
        


        

            

        




