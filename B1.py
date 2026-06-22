from abc import ABC, abstractmethod


# =========================
# ABSTRACT BASE CLASS
# =========================
class BaseAccount(ABC):
    bank_name = "Vietcombank"

    def __init__(self, account_number, owner_name, balance=0):
        self.account_number = account_number
        self.owner_name = owner_name
        self.__balance = balance

    # Property đọc số dư
    @property
    def balance(self):
        return self.__balance

    # Property tên chủ tài khoản
    @property
    def owner_name(self):
        return self.__owner_name

    @owner_name.setter
    def owner_name(self, name):
        self.__owner_name = " ".join(name.strip().upper().split())

    # Protected methods để lớp con thao tác số dư
    def _get_balance(self):
        return self.__balance

    def _set_balance(self, amount):
        self.__balance = amount

    # Abstract methods
    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    # Operator Overloading
    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance

    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance

    # Static Method
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # Class Method
    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name


# =========================
# SAVINGS ACCOUNT
# =========================
class SavingsAccount(BaseAccount):

    def __init__(self, account_number, owner_name, interest_rate):
        super().__init__(account_number, owner_name)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self._set_balance(self.balance + amount)

    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee

        if total > self.balance:
            raise ValueError("Không đủ số dư!")

        self._set_balance(self.balance - total)

        return fee

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._set_balance(self.balance + interest)
        return interest


# =========================
# CREDIT ACCOUNT
# =========================
class CreditAccount(BaseAccount):

    def __init__(self, account_number, owner_name, credit_limit):
        super().__init__(account_number, owner_name)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self._set_balance(self.balance + amount)

    def withdraw(self, amount):

        if self.balance - amount < -self.credit_limit:
            raise ValueError("Vượt quá hạn mức thấu chi cho phép!")

        self._set_balance(self.balance - amount)


# =========================
# MIXIN
# =========================
class DigitalPremiumMixin:

    def cashback_reward(self, amount):

        if amount > 5_000_000:
            cashback = amount * 0.01
            self.deposit(cashback)

            print(
                f"[Ưu đãi Premium] Hoàn tiền "
                f"{cashback:,.0f} VND vào tài khoản!"
            )


# =========================
# HYBRID ACCOUNT
# =========================
class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    pass


# =========================
# PAYMENT GATEWAYS
# =========================
class VNPayGateway:

    def execute_pay(self, account, amount):
        print(
            f"[VNPay] Đang kết nối tài khoản "
            f"{account.account_number}..."
        )


class ViettelMoneyGateway:

    def execute_pay(self, account, amount):
        print(
            f"[Viettel Money] Đang kết nối tài khoản "
            f"{account.account_number}..."
        )


# =========================
# DUCK TYPING FUNCTION
# =========================
def process_payment(payment_gateway, account, amount):

    try:
        payment_gateway.execute_pay(account, amount)

        account.withdraw(amount)

        print("Thanh toán thành công!")
        print(f"Số dư mới: {account.balance:,.0f} VND")

    except AttributeError:
        print(
            "Cổng thanh toán không hợp lệ "
            "hoặc chưa được tích hợp!"
        )

    except Exception as e:
        print("Lỗi:", e)


# =========================
# HELPER
# =========================
def choose_account(accounts):

    if not accounts:
        print("Chưa có tài khoản nào!")
        return None

    print("\nDanh sách tài khoản:")

    for i, acc in enumerate(accounts, start=1):
        print(
            f"{i}. {acc.owner_name} "
            f"({acc.account_number}) - "
            f"{acc.balance:,.0f} VND"
        )

    try:
        index = int(input("Chọn tài khoản: ")) - 1

        if 0 <= index < len(accounts):
            return accounts[index]

    except:
        pass

    print("Lựa chọn không hợp lệ!")
    return None


# =========================
# MAIN PROGRAM
# =========================
accounts = []
current_account = None

while True:

    print("\n===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
    print("1. Mở tài khoản mới")
    print("2. Xem thông tin & MRO")
    print("3. Giao dịch Nạp / Rút tiền")
    print("4. Áp dụng lãi suất")
    print("5. So sánh & Gộp tài khoản")
    print("6. Thanh toán hóa đơn")
    print("7. Thoát")
    print("==============================================")

    choice = input("Chọn chức năng (1-7): ")

    # ===================================
    # 1. CREATE ACCOUNT
    # ===================================
    if choice == "1":

        print("\n1. Savings Account")
        print("2. Credit Account")
        print("3. Hybrid Account")

        acc_type = input("Chọn loại tài khoản: ")

        acc_num = input("Nhập số tài khoản 10 chữ số: ")

        if not BaseAccount.validate_account_number(acc_num):
            print("Số tài khoản không hợp lệ!")
            continue

        owner = input("Nhập tên chủ tài khoản: ")

        try:

            if acc_type == "1":

                rate = float(input("Nhập lãi suất: "))

                account = SavingsAccount(
                    acc_num,
                    owner,
                    rate
                )

            elif acc_type == "2":

                limit = float(
                    input("Nhập hạn mức tín dụng: ")
                )

                account = CreditAccount(
                    acc_num,
                    owner,
                    limit
                )

            elif acc_type == "3":

                rate = float(input("Nhập lãi suất: "))

                account = HybridAccount(
                    acc_num,
                    owner,
                    rate
                )

            else:
                print("Loại tài khoản không hợp lệ!")
                continue

            accounts.append(account)
            current_account = account

            print("Mở tài khoản thành công!")
            print("Chủ tài khoản:", account.owner_name)

        except Exception as e:
            print("Lỗi:", e)

    # ===================================
    # 2. ACCOUNT INFO
    # ===================================
    elif choice == "2":

        if current_account is None:
            print("Hệ thống chưa có thông tin tài khoản!")
            continue

        print("\n--- THÔNG TIN TÀI KHOẢN ---")

        print(
            "Loại tài khoản:",
            type(current_account).__name__
        )

        print(
            "Ngân hàng:",
            current_account.bank_name
        )

        print(
            "Số tài khoản:",
            current_account.account_number
        )

        print(
            "Chủ tài khoản:",
            current_account.owner_name
        )

        print(
            f"Số dư: {current_account.balance:,.0f} VND"
        )

        print("\nMRO:")

        for cls in type(current_account).mro():
            print(cls.__name__)

    # ===================================
    # 3. TRANSACTION
    # ===================================
    elif choice == "3":

        if current_account is None:
            print("Chưa có tài khoản!")
            continue

        print("1. Nạp tiền")
        print("2. Rút tiền")

        action = input("Chọn: ")

        try:

            amount = float(
                input("Nhập số tiền: ")
            )

            if amount <= 0:
                raise ValueError(
                    "Số tiền phải > 0"
                )

            if action == "1":

                current_account.deposit(amount)

                if isinstance(
                        current_account,
                        DigitalPremiumMixin):
                    current_account.cashback_reward(
                        amount
                    )

                print("Nạp tiền thành công!")

            elif action == "2":

                if isinstance(
                        current_account,
                        SavingsAccount):

                    fee = current_account.withdraw(
                        amount
                    )

                    print(
                        f"Phí rút trước hạn: "
                        f"{fee:,.0f} VND"
                    )

                else:
                    current_account.withdraw(
                        amount
                    )

                print("Rút tiền thành công!")

            print(
                f"Số dư mới: "
                f"{current_account.balance:,.0f} VND"
            )

        except Exception as e:
            print("Lỗi:", e)

    # ===================================
    # 4. INTEREST
    # ===================================
    elif choice == "4":

        if current_account is None:
            print("Chưa có tài khoản!")
            continue

        if isinstance(
                current_account,
                (SavingsAccount, HybridAccount)):

            interest = (
                current_account.apply_interest()
            )

            print(
                f"Tiền lãi nhận được: "
                f"{interest:,.0f} VND"
            )

            print(
                f"Số dư mới: "
                f"{current_account.balance:,.0f} VND"
            )

        else:
            print(
                "Tài khoản tín dụng "
                "không hỗ trợ tính lãi!"
            )

    # ===================================
    # 5. OVERLOADING
    # ===================================
    elif choice == "5":

        if len(accounts) < 2:
            print(
                "Cần ít nhất 2 tài khoản!"
            )
            continue

        other = choose_account(accounts)

        if other is None or other == current_account:
            continue

        try:

            if current_account < other:
                print(
                    "Tài khoản hiện tại "
                    "nhỏ hơn tài khoản đối ứng."
                )
            else:
                print(
                    "Tài khoản hiện tại "
                    "lớn hơn hoặc bằng."
                )

            total = current_account + other

            print(
                f"Tổng số dư: "
                f"{total:,.0f} VND"
            )

        except TypeError:
            print(
                "Đối tượng không hợp lệ!"
            )

    # ===================================
    # 6. DUCK TYPING
    # ===================================
    elif choice == "6":

        if current_account is None:
            print("Chưa có tài khoản!")
            continue

        print("1. VNPay")
        print("2. Viettel Money")

        gateway_choice = input("Chọn: ")

        amount = float(
            input("Nhập số tiền hóa đơn: ")
        )

        if gateway_choice == "1":
            gateway = VNPayGateway()

        elif gateway_choice == "2":
            gateway = ViettelMoneyGateway()

        else:
            gateway = object()

        process_payment(
            gateway,
            current_account,
            amount
        )

    # ===================================
    # 7. EXIT
    # ===================================
    elif choice == "7":

        print(
            "Cảm ơn đã sử dụng "
            "Vietcombank Digibank Pro!"
        )
        break

    else:
        print("Lựa chọn không hợp lệ!")