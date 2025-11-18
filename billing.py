from sales import MENU

class Billing:
    def __init__(self, initial_cash=100000):
        self.total_sales = 0
        self.sales_count = {key: 0 for key in MENU.keys()}
        self.cash_register = initial_cash
        self.inventory_cost = 0

    def process_payment(self, menu_choice, amount, quantity=1):
        if menu_choice not in MENU:
            print("잘못된 메뉴 선택입니다.")
            return False, amount
            
        total = MENU[menu_choice]["price"] * quantity
        if amount < total:
            print("금액이 부족합니다.")
            return False, amount
            
        change = amount - total
        
        if change > self.cash_register:
            print("죄약합니다. 거스름돈이 부족합니다.")
            return False, amount
        
        self.cash_register += amount
        self.total_sales += total
        self.sales_count[menu_choice] += quantity
        self.cash_register -= change
    
        return True, change

    def add_inventory_cost(self, item):
        costs = {"coffee_beans": 3000, "milk": 2000, "water": 1000}
        cost = costs.get(item, 0)
        self.cash_register -= cost
        self.inventory_cost += cost

    def show_cash_status(self):
        net_profit = self.total_sales - self.inventory_cost
        print(f"\n=== 매출 현황 ===")
        print(f"보유 현금: {self.cash_register:,}원")
        print(f"총 매출: {self.total_sales:,}원")
        print(f"순이익: {net_profit:,}원")