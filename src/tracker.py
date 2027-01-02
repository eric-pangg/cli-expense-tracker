# Main logic: add, del, filter, total.
from storage import save_data, load_data

class Tracker:
    def __init__(self):
        self.expense_list = load_data()
        self.next_id = 1 # ID starts at 1

    def add_item(self, item_name, price, category):
        self.expense_list.append({
            "id": self.next_id,
            "name": item_name,
            "price": price,
            "category": category
        })
        self.next_id += 1
        save_data(self.expense_list)
        return "\nItem successfully added!"

    def empty_check(self):
        if len(self.expense_list) == 0:
            return False
        else:
            return True

    def show_items(self):
        lines = []
        if self.empty_check() != False:
            print("\nList of items: ")
            for i, info in enumerate(self.expense_list, start=1):
                line = f"{i}: {info["name"]} - {info["price"]} - {info["category"]}"
                lines.append(line)
            return "\n".join(lines)
        else:
            return "\nThe list is empty! nothing to delete. Add one first."

    def show_total(self):
        total = 0
        for item in self.expense_list:
            total += item["price"]
        return f"Total Price: {total}"

    def del_items(self, del_idx):
        self.expense_list.pop(del_idx)
        return "\nDelete Successfull!"

    def show_filtered_items(self, choice):
        lines = []
        total_filtered = 0
        
        if self.empty_check() != False:            
            match choice:
                case "F":
                    for info in self.expense_list:
                        if info.get("category") == "F":
                            line = f"{len(lines) + 1}: {info['name']} - {info['price']}"
                            lines.append(line)
                            total_filtered += info["price"]
                    if len(lines) == 0:
                        lines.append("No filtered result! Add one first.")
                    return "\n".join(lines), total_filtered

                case "D":
                    for info in self.expense_list:
                        if info.get("category") == "D":
                            line = f"{len(lines) + 1}: {info['name']} - {info['price']}"
                            lines.append(line)
                            total_filtered += info["price"]
                    if len(lines) == 0:
                        lines.append("No filtered result! Add one first.")
                    return "\n".join(lines), total_filtered
                    

                case "MSC":
                    for info in self.expense_list:
                        if info.get("category") == "MSC":
                            line = f"{len(lines) + 1}: {info['name']} - {info['price']}"
                            lines.append(line)
                            total_filtered += info["price"]
                    if len(lines) == 0:
                        lines.append("No filtered result! Add one first.")
                    return "\n".join(lines), total_filtered
                    

                case _: # double check
                    return "\nInvalid! Only F, D, and MSC is allowed!", 0
                
        else:
            return "\nNo datas yet! Add one first."

                
                    




        
        

        






        

        

        



