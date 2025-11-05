from src.solution import (
    Account,
    BalanceTransferService,
    AccountId,
    Money,
)

class TestBalanceTransferService:

    def test_balance_transfer(self):
        # GIVEN
        from_account = Account(
            id=AccountId("account_1"),
            balance=Money("100")
        )
        to_account = Account(
            id=AccountId("account_2"),
            balance=Money("100")
        )
        amount = Money("20")
        service = BalanceTransferService()
        # WHEN
        service.transfer(from_account, to_account, amount)
        # THEN
        assert from_account.balance == Money("80")
        assert to_account.balance == Money("120")

    # No more tests were required
