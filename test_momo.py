import pytest
from momo import deposit, transfer, reset_balance_for_test, wallet_balance


# Fixture chạy trước mỗi test để reset số dư về 0
@pytest.fixture(autouse=True)
def setup_environment():
    reset_balance_for_test(0.0)


def test_deposit_success():
    """Kiểm tra nạp tiền đúng có tăng số dư không."""
    deposit(500000.0)
    import momo

    assert momo.wallet_balance == 500000.0


def test_transfer_insufficient_balance():
    """Kiểm tra hàm chuyển tiền có raise ValueError khi số dư không đủ."""
    reset_balance_for_test(300000.0)

    with pytest.raises(ValueError) as exc_info:
        transfer("0987654321", 500000.0)

    assert "Số dư của bạn không đủ" in str(exc_info.value)


def test_invalid_amount():
    """Kiểm tra xem có raise ValueError khi nạp tiền âm không."""
    with pytest.raises(ValueError) as exc_info:
        deposit(-100000.0)

    assert "phải lớn hơn 0" in str(exc_info.value)
