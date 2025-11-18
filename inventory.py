# 재고 상태
status = {
    "coffee_beans": 1000,  # g
    "milk": 1000,          # ml
    "water": 1000,         # ml
}

def show_inventory():
    """재고 현황을 표시합니다."""
    print(f"재고: 커피빈 {status['coffee_beans']}g, 우유 {status['milk']}ml, 물 {status['water']}ml")

def add_inventory(item, amount, billing=None):
    """재고를 추가합니다."""
    if item in status:
        status[item] += amount
        if billing:
            billing.add_inventory_cost(item)
        print(f"{item}을(를) {amount}만큼 추가했습니다.")
    else:
        print("잘못된 재고 항목입니다.")

def use_inventory(item, amount):
    """재고를 사용합니다."""
    if status[item] >= amount:
        status[item] -= amount
        return True
    return False