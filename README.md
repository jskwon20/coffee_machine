# 커피 자판기 프로그램

Python으로 구현한 커피 자판기 시뮬레이션 프로그램입니다.

## 기능

### 사용자 모드
- 커피 메뉴 선택 (에스프레소, 라떼, 카푸치노)
- 잔 수 선택 및 결제
- 거스름돈 반환

### 관리자 모드
- 재고 관리 (커피빈, 우유, 물)
- 매출 현황 확인 (보유현금, 총매출, 순이익)
- 재고 추가 시 비용 자동 차감

## 설치

```bash
pip install -r requirements.txt
```

## 설정

1. `.env.example` 파일을 `.env`로 복사
2. `.env` 파일에서 관리자 비밀번호 설정

```bash
cp .env.example .env
```

`.env` 파일 내용:
```
ADMIN_PASSWORD=your_password_here
```

## 실행 방법

```bash
python main.py
```

## 메뉴 및 가격

- 에스프레소: 3,000원
- 라떼: 4,000원
- 카푸치노: 4,500원

## 재고 추가 비용

- 커피빈 100g: 3,000원
- 우유 100ml: 2,000원
- 물 100ml: 1,000원

## 파일 구조

- `main.py`: 메인 프로그램
- `sales.py`: 메뉴 및 커피 제조
- `inventory.py`: 재고 관리
- `billing.py`: 결제 및 매출 관리
- `.env`: 환경 설정 (Git에 커밋되지 않음)
- `.env.example`: 환경 설정 예시
