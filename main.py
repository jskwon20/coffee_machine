status = {
    "coffee_beans": 1000,  # g
    "milk": 1000,          # ml
    "water": 1000,         # ml
}

def admin_mode():
    print(f"재고: 커피빈 {status['coffee_beans']}g, 우유 {status['milk']}ml, 물 {status['water']}ml")
    print("재고를 추가합니다.")
    print("1. 커피빈")
    print("2. 우유")
    print("3. 물")
    print("4. 돌아가기")
    
    choice = input("선택하세요 (1-4): ")
    
    if choice == '1':
        print("커피빈을 추가합니다.")
        status['coffee_beans'] += 100
    elif choice == '2':
        print("우유를 추가합니다.")
        status['milk'] += 100
    elif choice == '3':
        print("물을 추가합니다.")
        status['water'] += 100
    elif choice == '4':
        print("돌아갑니다.")
        return
    else:
        print("잘못된 선택입니다.")
        return



while True: 
    print("어떤 커피를 주문하시겠습니까?")
    print("1. 에스프레소")
    print("2. 라떼")
    print("3. 카푸치노")
    print("4. 종료")
    print("5. 관리자 모드")

    choice = input("선택하세요 (1-5): ")

    if choice == '1':
        print("에스프레소를 주문하셨습니다.")
    elif choice == '2':
        print("라떼를 주문하셨습니다.")
    elif choice == '3':
        print("카푸치노를 주문하셨습니다.")
    elif choice == '4':
        print("종료합니다.")
        break
    elif choice == '5':
        print("비밀번호를 입력하세요")
        password = input("비밀번호: ")
        if password == "1121":
            print("관리자 모드입니다.")
            admin_mode()
            continue
        else:
            print("비밀번호가 틀렸습니다.")
            continue
    else:
        print("잘못된 선택입니다.")
        continue

    def make_coffee():
        if choice == '1':
            print("에스프레소를 만들고 있습니다.")
        elif choice == '2':
            print("라떼를 만들고 있습니다.")
        elif choice == '3':
            print("카푸치노를 만들고 있습니다.")
        elif choice == '4':
            print("종료합니다.")
            return

