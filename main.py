from tracker import Tracker

class Main:
    def __init__(self):
        self.tracker = Tracker()
        
    def main(self):
        print("\n=== CLI EXPENSE TRACKER SYSTEM ===")
        print("1. Add Item")
        print("2. Show Item")
        print("3. Delete Item")
        print("4. Filter & Show Item")
        print("0. Exit")

        choice = input("Your Choice: ")
        return choice


    def new_item(self):
        try:
            item_name = input("Item Name: ").strip()
            price = int(input("Price: "))
            category = input("Category (F, D, MSC): ").strip().upper()

            if price < 0:
                print("\nInvalid! Price must not be negative")

            if category not in ("F", "D", "MSC"):
                print("\nInvalid! Only F, D, and MSC is allowed.")

            print(self.tracker.add_item(item_name, price, category))

        except ValueError:
            print("Invalid price! Only digits are allowed.")

    def show_item(self):
        print(self.tracker.show_items())

    def delete_item(self):
        if self.tracker.empty_check() != True:
            print("\nThe list is empty! nothing to delete. Add one first.")
        else:
            self.show_item()
            try:
                del_id = int(input("\nWhich item do you wish to delete? ID > "))
            except ValueError:
                print("Invalid choice! only digits are allowed.")
            
            del_idx = del_id - 1 # we want an index, user choose in id, which is 1 larger.

            if del_id > len(self.tracker.expense_list): # if desired id is bigger than the length, it doesnt exist.
                print(f"\nId {del_id} does not exist.") 
            else:
                print(self.tracker.del_items(del_idx))

    def filter_item(self):
        if self.tracker.empty_check() != True:
            print("\nThe list is empty! Add one first.")
        else:
            choice = input("\nWhich 'category' do you want to see? (F, D, MSC) > ").strip().upper()
            if choice not in ("F", "D", "MSC"):
                print("Invalid! Only F, D, and MSC is allowed!")

            text, total_filtered = self.tracker.show_filtered_items(choice)
            print(text)
            print(f"\nTotal price for this category: {total_filtered}")




if __name__ == "__main__":
    app = Main()

    while True:
        choice = app.main()
        match choice:
            case "1":
                app.new_item()
            case "2":
                app.show_item()
                print(app.tracker.show_total())
            case "3":
                app.delete_item()
            case "4":
                app.filter_item()
            case "0":
                print("Bye!")
                break
            case _:
                print("Invalid input. CHooce 0-4 only")


        
            

        
        


        

            

        




