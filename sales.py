from inventory import use_inventory, show_inventory

MENU = {
    "1": {"name": "에스프레소", "coffee_beans": 30, "water": 30, "milk": 0, "price": 3000},
    "2": {"name": "라떼", "coffee_beans": 20, "water": 100, "milk": 150, "price": 4000},
    "3": {"name": "카푸치노", "coffee_beans": 20, "water": 100, "milk": 150, "price": 4500}
}

def show_menu():
    """메뉴를 표시합니다."""
    print("\n=== 커피 메뉴 ===")
    for key, item in MENU.items():
        print(f"{key}. {item['name']} - {item['price']}원")

def make_coffee(choice):
    """커피를 만듭니다."""
    if choice not in MENU:
        print("잘못된 메뉴 선택입니다.")
        return False
    
    drink = MENU[choice]
    print(f"\n{drink['name']}를(을) 만들고 있습니다...")
    
    # 재고 확인
    if (use_inventory("coffee_beans", drink["coffee_beans"]) and
        use_inventory("water", drink["water"]) and
        use_inventory("milk", drink["milk"])):
        print(f"☕ {drink['name']}가 완성되었습니다!")
        return True
    else:
        print("재고가 부족합니다. 관리자에게 문의하세요.")
        return False