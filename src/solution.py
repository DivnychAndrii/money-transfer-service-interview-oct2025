from typing import NewType
from decimal import Decimal
from dataclasses import dataclass, field
from threading import Lock


class Money(Decimal): ...


class AmountIsNegativeError(Exception): ...


class InsufficientFundsError(Exception): ...


AccountId = NewType('AccountId', str)


@dataclass
class Account:
    id: AccountId
    balance: Money

    lock: Lock = field(default_factory=Lock)

    def withdraw(self, amount: Money) -> None:
        self.balance -= amount

    def deposit(self, amount: Money) -> None:
        self.balance += amount


class BalanceTransferService:
    @staticmethod
    def transfer(
        from_account: Account, to_account: Account, amount: Money
    ) -> None:
        if amount < 0:
            raise AmountIsNegativeError

        first, second = sorted(
            [from_account, to_account],
            key=lambda acc: acc.id
        )
        with first.lock, second.lock:

            if from_account.balance < amount:
                raise InsufficientFundsError

            from_account.withdraw(amount)
            to_account.deposit(amount)
