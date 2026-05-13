import random

class DebitAccount:
    def __init__(self):
        self._balance = 0
        self._prcnt_withdraw = 0.01
        self._prcnt_deposit = 0
        self.__card = self._create_card()
        self._list_transactions = []
        
    def _create_card(self):
        card = '' 
        for _ in range(4):
            card += str(random.randint(0,9))
        return card

    @property
    def card(self):
        return self.__card
    
    def deposit(self, money):
        if type(money) == float:
            self._balance += money
            self._list_transactions.append(f'[Deposit] {money} Balance after: {self._balance}')

    def withdraw(self, money):
        if type(money) == float:
            withdraw_value = money + money * self._prcnt_withdraw
            if withdraw_value <= self._balance:
                self._balance -= withdraw_value
                self._list_transactions.append(f'[Withdraw] {money} Balance after: {self._balance}')

    def __str__(self): 
        transactions = ''
        for idx in range(len(self._list_transactions)):
            trn = self._list_transactions[idx]
            transactions += f'{idx+1}) {trn}\n'
        return f'money: {self._balance},\nTransactions:\n{transactions}'


class DepositAccount(DebitAccount):
    def __init__(self, money):
        super().__init__()
        self._balance = money
        self.__count_deposit = 0
        self.__count_operation = 0
        self._prcnt_withdraw = 0.05
        self._prcnt_deposit = 0.04
    
    def deposit(self, money):
        super().deposit(money)
        self.__count_deposit += 1
        self.__up_deposit()

    
    def withdraw(self, money):
        if self.__count_deposit >= 3:
            if type(money) == int:
                withdraw_value = money + money * self._prcnt_withdraw
                if withdraw_value <= self._balance:
                    self._balance -= withdraw_value
                    self.__up_deposit()
                    self._list_transactions.append(f'[Withdraw] {money} Balance after: {self._balance}')

    def __up_deposit(self):
        self.__count_operation += 1
        if self.__count_operation == 3:
           self._balance = self._balance + self._balance * self._prcnt_deposit
           self.__count_operation = 0

    def __str__(self):
        self.__up_deposit()
        return super().__str__()


class CreditAccount(DebitAccount):
    def __init__(self):
        super().__init__()
        self.__limit_credit = -10000
        self._prcnt_withdraw = 0.08

    def withdraw(self, money):
        res = self._balance - money - (money * self._prcnt_withdraw)
        if res >= self.__limit_credit:
            self._balance = res
            self._list_transactions.append(f'[Withdraw] {money} Balance after: {self._balance}')

    def __str__(self):
        if self._balance >= 0:
            return super.__str__()
        transactions = ''
        for idx in range(len(self._list_transactions)):
            trn = self._list_transactions[idx]
            transactions += f'{idx+1}) {trn}\n'
        return f'money: {self._balance} [credit]\nTransaction:\n{transactions}'

class Bank:
    def __init__(self):
        self.__cards = []

    def add_cards(self, card):
        self.__cards.append(card)

    def get_card(self, number_card):
        for card_obj in self.__cards:
            if card_obj.card == number_card:
                return card_obj


if __name__ == "__main__":
    bank = Bank()
    menu = None
    while menu != 5:
        print("1 - Открыть счёт")
        print("2 - Пополнить счёт")
        print("3 - Снять деньги")
        print("4 - Посмотреть счёт")
        print("5 - Выйти")
        menu = int(input("Enter number:"))

        if menu == 1:
            name = input("Enter the name:")
            print("1 - Открыть дебетовый счёт")
            print("2 - Открыть депозитный счёт")
            print("3 - Открыть кредитный счёт")
            score = int(input("Введите тип счёта:"))
            if score == 1:
                deb_account = DebitAccount()
                bank.add_cards(deb_account)
                print(f'Клиент: {name}')
                print("Дебетовый счёт открыт")
                print(f'Номер карты: {deb_account.card}')
            if score == 2:
                money = float(input("Enter the sum:"))
                if money < 1000:
                    print("Недостаточно средств")
                else:
                    dep_account = DepositAccount(money)
                    bank.add_cards(dep_account)
                    print(f'Клиент: {name}')
                    print("Депозитный счёт открыт")
                    print(f'Номер карты: {dep_account.card}')
            if score == 3:
                cred_account = CreditAccount()
                bank.add_cards(cred_account)
                print(f'Клиент: {name}')
                print("Кредитный счёт открты")
                print(f'Номер карты: {cred_account.card}')
        elif menu == 2:
            card_number = input('Введите номер карты: ')
            money = float(input("Введите сумму пополнения: "))
            card = bank.get_card(card_number)
            if card:
                card.deposit(money)
            else:
                print('Неверный номер карты')
        elif menu == 3:
            card_number = input('Введите номер карты: ')
            money = float(input("Введите сумму снятия: "))
            card = bank.get_card(card_number)
            if card:
                card.withdraw(money)
            else:
                print('Неверный номер карты')
        elif menu == 4:
            card_number = input('Введите номер карты: ')
            if card_number:
                card = bank.get_card(card_number)
            else:
                print('Неверный номер карты')
            print(card)
    print('Выход')


