# Main logic: add, del, filter, total.

class Tracker:
    def __init__(self):
        self.expense_list = []
        self.next_id = 1 # ID starts at 1

    def add_item(self, item_name, price, category):
        self.expense_list.append({
            "id": self.next_id,
            "name": item_name,
            "price": price,
            "category": category
        })
        self.next_id += 1
        return "Item successfully added!"

    def show_items(self):
        lines = []
        for items in self.expense_list:
            for i, info in enumerate(self.expense_list, start=1):
                line = f"{i}: {info["name"]} - {info["price"]} - {info["category"]}"
                lines.append(line)
        return "\n".join(lines)
                
        

        

        



