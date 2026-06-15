import logging

# ==========================================
# CẤU HÌNH LOGGING
# ==========================================
logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# ==========================================
# GLOBAL STATE (Trạng thái hệ thống)
# ==========================================
wallet_balance = 0.0


# ==========================================
# BUSINESS LOGIC (Nghiệp vụ cốt lõi)
# ==========================================
def deposit(amount: float) -> None:
    """
    Xử lý nạp tiền vào ví.
    Cập nhật số dư và ghi log tương ứng.
    """
    global wallet_balance
    if amount <= 0:
        logging.error(f"ValueError: Attempted to process {amount:g} VND.")
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")

    wallet_balance += amount
    logging.info(
        f"Deposit successful: +{amount:g} VND. Current Balance: {wallet_balance:g}"
    )
    print(f"\nNạp tiền thành công: +{amount:,.0f} VND")
    print(f"Số dư hiện tại: {wallet_balance:,.0f} VND")


def transfer(phone: str, amount: float) -> None:
    """
    Xử lý chuyển tiền đến số điện thoại khác.
    Kiểm tra định dạng, số dư, và phân loại log giao dịch.
    """
    global wallet_balance

    if not (phone.isdigit() and len(phone) == 10):
        print("\nLỗi: Số điện thoại không hợp lệ (phải gồm 10 chữ số).")
        return

    if amount <= 0:
        logging.error(f"ValueError: Attempted to process {amount:g} VND.")
        raise ValueError("Số tiền giao dịch phải lớn hơn 0.")

    if amount > wallet_balance:
        logging.error(
            f"ValueError: Attempted to transfer {amount:g} VND "
            f"with balance {wallet_balance:g} VND."
        )
        raise ValueError("Giao dịch thất bại: Số dư của bạn không đủ.")

    if amount >= 10_000_000:
        logging.warning(f"High value transaction detected: {amount:g} VND to {phone}")

    wallet_balance -= amount
    logging.info(
        f"Transfer successful: -{amount:g} VND to {phone}. "
        f"Current Balance: {wallet_balance:g}"
    )
    print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
    print(f"Số tiền đã chuyển: {amount:,.0f} VND")
    print(f"Số dư còn lại: {wallet_balance:,.0f} VND")


def check_balance() -> float:
    """
    Hiển thị và trả về số dư hiện tại của ví.
    """
    global wallet_balance
    logging.info(f"Balance checked. Current Balance: {wallet_balance:g}")
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {wallet_balance:,.0f} VND")
    return wallet_balance


def reset_balance_for_test(amount: float = 0.0) -> None:
    """Hàm hỗ trợ riêng cho Unit Test để dọn dẹp state."""
    global wallet_balance
    wallet_balance = amount


# ==========================================
# CLI MENU & TƯƠNG TÁC NGƯỜI DÙNG
# ==========================================
def display_menu() -> None:
    """Hiển thị giao diện menu hệ thống."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("=======================================")


def handle_value_error(e: ValueError, context: str) -> None:
    """Hàm phụ trợ để xử lý chung lỗi ValueError dựa trên thông báo lỗi."""
    custom_messages = [
        "Số tiền giao dịch phải lớn hơn 0.",
        "Giao dịch thất bại: Số dư của bạn không đủ.",
    ]
    if str(e) in custom_messages:
        print(f"\nLỗi: {e}")
    else:
        logging.error(f"ValueError: Invalid numeric input for {context}.")
        print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")


def main() -> None:
    """Vòng lặp chính của chương trình."""
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("\n--- NẠP TIỀN VÀO VÍ ---")
            try:
                amount_str = input("Nhập số tiền cần nạp: ")
                amount = float(amount_str)
                deposit(amount)
            except ValueError as e:
                handle_value_error(e, "deposit")

        elif choice == "2":
            print("\n--- CHUYỂN TIỀN ---")
            phone = input("Nhập số điện thoại người nhận: ").strip()
            try:
                amount_str = input("Nhập số tiền cần chuyển: ")
                amount = float(amount_str)
                transfer(phone, amount)
            except ValueError as e:
                handle_value_error(e, "transfer")

        elif choice == "3":
            check_balance()

        elif choice == "4":
            logging.info("System shutdown")
            print("\nCảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn từ 1-4.")


if __name__ == "__main__":
    main()
