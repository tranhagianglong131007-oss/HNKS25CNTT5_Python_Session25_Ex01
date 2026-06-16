from tabulate import tabulate

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0
        self.is_active = True

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name.strip():
            print("Tên tài khoản không được để trống")
            return
        self._account_name = new_name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        print(f"Số dư mới: {self.balance:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            print(f"Số dư hiện tại: {self.balance:,} VND")
            return
        self.__balance -= total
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

accounts = [
    BankAccount("1234567890", "nguyen van an"),
    BankAccount("9876543210", "tran thi binh")
]

def display_accounts(lst):
    if not lst:
        print("Hệ thống chưa có thông tin tài khoản")
        print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
        return
    table = []
    for acc in lst:
        status = "ĐANG HOẠT ĐỘNG" if acc.is_active else "NGƯNG HOẠT ĐỘNG"
        table.append([acc.account_number, acc.account_name, acc.balance, status])
    print(tabulate(table, headers="keys", tablefmt="github"))


def add_account(lst):
    new_acc = input("Nhập số tài khoản (10 chữ số): ")
    
    if not BankAccount.validate_account_number(new_acc):
        print("Số tài khoản không hợp lệ")
        return
    
    
    for acc in lst:
        if acc.account_number == new_acc:
            print("Số tài khoản đã tồn tại")
            return
        
    new_name = input("Nhập tên chủ tài khoản: ")
    new_account = BankAccount(new_acc, new_name)
    
    lst.append(new_account)
    print("Mở tài khoản thành công!")
    new_account.display_info()


def transaction(lst):
    acc_num = input("Nhập số tài khoản cần giao dịch: ")
    account = next((acc for acc in lst if acc.account_number == acc_num), None)
    
    if account is None:
        print("Không tìm thấy tài khoản")
        return
    
    print("1. Nạp tiền 2. Rút tiền")
    choice = input("Chọn loại giao dịch: ")
    try:
        amount = int(input("Nhập số tiền: "))
    except ValueError:
        print("Số tiền không hợp lệ")
        return
    match choice:
        case "1":
            account.deposit(amount)
        case "2":
            account.withdraw(amount)
        case _:
            print("Lựa chọn không hợp lệ")


def update_name(lst):
    acc_num = input("Nhập số tài khoản cần đổi tên: ")
    account = next((acc for acc in lst if acc.account_number == acc_num), None)
    if account is None:
        print("Không tìm thấy tài khoản")
        return
    new_name = input("Nhập tên mới: ")
    account.account_name = new_name
    if new_name.strip():
        print(f"Cập nhật thành công. Tên mới: {account.account_name}")


def change_fee():
    print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
    try:
        new_fee = int(input("Nhập phí giao dịch mới: "))
    except ValueError:
        print("Phí giao dịch phải là số nguyên")
        return
    BankAccount.update_transaction_fee(new_fee)

while True:
    choose = input("""
    === VIETCOMBANK DIGIBANK SIMULATOR ===
    1. Mở tài khoản mới
    2. Xem thông tin tài khoản
    3. Giao dịch Nạp / Rút tiền
    4. Cập nhật Tên chủ tài khoản
    5. Đổi phí giao dịch hệ thống
    6. Thoát chương trình
    =======================================
    Chọn chức năng (1-6): """)

    match choose:
        case "1":
            add_account(accounts)
        case "2":
            display_accounts(accounts)
        case "3":
            transaction(accounts)
        case "4":
            update_name(accounts)
        case "5":
            change_fee()
        case "6":
            print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
            break
        case _:
            print("Lựa chọn không hợp lệ")
