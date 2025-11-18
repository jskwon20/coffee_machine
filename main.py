import sys
import os
from dotenv import load_dotenv
from inventory import show_inventory, add_inventory
from sales import show_menu, make_coffee, MENU
from billing import Billing

load_dotenv()

def admin_mode(billing):
    """관리자 모드"""
    while True:
        print("\n=== 관리자 모드 ===")
        show_inventory()
        print("1. 재고 추가")
        print("2. 매출 현황")
        print("3. 돌아가기")
        
        try:
            choice = input("선택하세요 (1-3): ")
        except (KeyboardInterrupt, EOFError):
            print("\n")
            break
        
        if choice == '1':
            print("\n추가할 재고를 선택하세요:")
            print("1. 커피빈 (+100g) - 3000원")
            print("2. 우유 (+100ml) - 2000원")
            print("3. 물 (+100ml) - 1000원")
            try:
                item_choice = input("선택 (1-3): ")
            except (KeyboardInterrupt, EOFError):
                print("\n")
                continue
            
            items = {"1": "coffee_beans", "2": "milk", "3": "water"}
            if item_choice in items:
                add_inventory(items[item_choice], 100, billing)
            else:
                print("잘못된 선택입니다.")
                
        elif choice == '2':
            billing.show_cash_status()
        elif choice == '3':
            break
        else:
            print("잘못된 선택입니다.")

def main():
    billing = Billing()
    
    try:
        while True:
            print("\n=== 커피 자판기 ===")
            show_menu()
            print("4. 종료")
            print("5. 관리자 모드")
            
            try:
                choice = input("선택하세요 (1-5): ")
            except (KeyboardInterrupt, EOFError):
                print("\n이용해주셔서 감사합니다.")
                sys.exit(0)

            if choice in ['1', '2', '3']:
                print(f"\n{MENU[choice]['name']}를 선택하셨습니다.")
                try:
                    quantity = int(input("잔 수를 입력하세요: "))
                    total_price = MENU[choice]['price'] * quantity
                    print(f"총 금액: {total_price:,}원")
                    amount = int(input("금액을 투입해주세요: "))
                except (KeyboardInterrupt, EOFError):
                    print("\n취소되었습니다.")
                    continue
                except ValueError:
                    print("올바른 숫자를 입력하세요.")
                    continue
                
                success, change = billing.process_payment(choice, amount, quantity)
                if success:
                    for _ in range(quantity):
                        if not make_coffee(choice):
                            break
                    print(f"거스름돈: {change}원")
                else:
                    print("결제에 실패했습니다.")
                    
            elif choice == '4':
                print("이용해주셔서 감사합니다.")
                break
                
            elif choice == '5':
                admin_password = os.getenv('ADMIN_PASSWORD')
                if not admin_password:
                    print("관리자 비밀번호가 설정되지 않았습니다.")
                    continue
                try:
                    password = input("비밀번호를 입력하세요: ")
                except (KeyboardInterrupt, EOFError):
                    print("\n취소되었습니다.")
                    continue
                if password == admin_password:
                    admin_mode(billing)
                else:
                    print("잘못된 비밀번호입니다.")
            else:
                print("잘못된 선택입니다. 다시 시도해주세요.")
    except KeyboardInterrupt:
        print("\n이용해주셔서 감사합니다.")
        sys.exit(0)

if __name__ == "__main__":
    main()