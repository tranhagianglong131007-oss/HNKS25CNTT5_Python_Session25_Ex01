class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0

    # lấy ra số dư
    @property
    def balance(self):
        return self.__balance

    # lấy ra tên tài khoản
    @property
    def account_name(self):
        return self._account_name

    # cập nhật tên tài khoản
    @account_name.setter
    def account_name(self, new_name):
        if not new_name or not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        self._account_name = new_name.strip().upper()

    # Kiểm tra số tài khoản hợp lệ
    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND")
            return
        
        cls.transaction_fee = new_fee
        print(
            f"Đã cập nhật phí giao dịch toàn hệ thống thành {cls.transaction_fee:,} VND"
        )

    # nạp tiền
    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    # rút tiền
    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return

        total_deduction = amount + BankAccount.transaction_fee

        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư mới: {self.balance:,} VND")
            return
        
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def open_new_account():
    print("--- MỞ TÀI KHOẢN MỚI ---")
    acc_num = input("Nhập số tài khoản 10 chữ số: ")
    while not BankAccount.validate_account_number(acc_num):
        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")
        acc_num = input("Nhập số tài khoản 10 chữ số: ")

    acc_name = input("Nhập tên chủ tài khoản: ")
    new_account = BankAccount(acc_num, acc_name)

    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {new_account.account_number}")
    print(f"Tên chủ tài khoản: {new_account.account_name}")

    return new_account


def view_account_info(account):
    if account is None:
        print(
            "Hệ thống chưa có thông tin tài khoản Vui lòng mở tài khoản ở Chức năng 1 trước."
        )
        return
    account.display_info()

def handle_transaction(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")
    choose = input("Chọn loại giao dịch (1-2): ")

    try:
        match choose:
            case "1":
                amount = int(input("Nhập số tiền giao dịch: "))
                account.deposit(amount)
            case "2":
                amount = int(input("Nhập số tiền giao dịch: "))
                account.withdraw(amount)
            case _:
                print("Lựa chọn không hợp lệ.")
    except ValueError:
        print("Số tiền nhập vào không hợp lệ (Phải là số nguyên).")

def update_account_name(account):
    if account is None:
        print("Hệ thống chưa có thông tin tài khoản Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return

    print("--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
    new_name = input("Nhập tên mới: ")
    account.account_name = new_name

    if new_name.strip():
        print(f"Cập nhật thành công. Tên mới: {account.account_name}")


def change_system_fee():
    print("--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
        BankAccount.update_fee(new_fee)
        
    except ValueError:
        print("Phí giao dịch phải là số nguyên.")


def main():
    current_account = None
    while True:
        choice = input("""
        ===== VIETCOMBANK DIGIBANK SIMULATOR =====
        1. Mở tài khoản mới
        2. Xem thông tin tài khoản
        3. Giao dịch Nạp / Rút tiền
        4. Cập nhật Tên chủ tài khoản
        5. Đổi phí giao dịch hệ thống
        6. Thoát chương trình
        ==========================================
        Chọn chức năng (1-6):  """).strip()

        match choice:
            case "1":
                current_account = open_new_account()
            case "2":
                view_account_info(current_account)
            case "3":
                handle_transaction(current_account)
            case "4":
                update_account_name(current_account)
            case "5":
                change_system_fee()
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Vui lòng chọn từ 1 đến 6")

    main()
