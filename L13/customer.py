from time import time, sleep
from datetime import datetime


class PersonalAccount:
    def __init__(self, name, address, national_id, email, username, password, *phones):
        self.name = name
        self.address = address
        self.national_id = national_id
        self.email = email
        self.username = username
        self.password = password
        self.phones = list(phones if len(phones) > 1 else phones[0])

        self.account_number = self.generate_account_number()

        self.balance = 0
        self.history = []

        self.account_type = None
        self.init_fees = None
        self.max_monthly_output = None
        self.min_balance = None
        self.max_balance = None

        self.account_activated = False
        sleep(0.1)

    @staticmethod
    def generate_account_number():
        number = str(time()).replace('.', '')

        if len(number) >= 16:
            number = number[:16]
        else:
            while len(number) < 16:
                number += '0'

        return '-'.join([number[i:i + 4] for i in range(0, 16, 4)])

    def set_account_type(self, account_type):
        self.account_type = account_type
        if account_type == 'Saving':
            self.init_fees = 50
            self.max_monthly_output = 20000
            self.min_balance = 1000
            self.max_balance = 100000
        elif account_type == 'Current':
            self.init_fees = 100
            self.max_monthly_output = 200000
            self.min_balance = 0
            self.max_balance = 1000000
        self.balance -= self.init_fees

    @classmethod
    def saving_account(cls, name, address, national_id, email, username, password, *phones):
        result = cls(name, address, national_id, email, username, password, phones)
        result.set_account_type('Saving')
        result.account_activated = True
        return result

    @classmethod
    def current_account(cls, name, address, national_id, email, username, password, *phones):
        result = cls(name, address, national_id, email, username, password, phones)
        result.set_account_type('Current')
        result.account_activated = True
        return result

    def add_operation(self, sender_account_number, operation, amount, subject, receiver_account_number):
        balance_before = self.balance

        if self.account_number == sender_account_number:
            self.balance -= amount
        elif self.account_number == receiver_account_number:
            self.balance += amount
        else:
            raise ValueError()

        balance_after = self.balance

        self.history.append((
            sender_account_number,  # 0
            balance_before,  # 1
            balance_after,  # 2
            operation,  # 3
            amount,  # 4
            subject,  # 5
            receiver_account_number,  # 6
            datetime.now()  # 7
        ))

    def get_customer_info(self):
        return {
            "Name": self.name,
            "Address": self.address,
            "National ID": self.national_id,
            "Email": self.email,
            "Username": self.username,
            "Phones Numbers": str(self.phones).replace(',', ' -'),
            "Account Number": self.account_number,
            "Password": self.password,
            "Balance": self.balance,
        }

    def __getitem__(self, item):
        return eval('self.' + item)

    def __repr__(self):
        return str(self.get_customer_info())[1:-1].replace(', ', '\n').replace("'", "").replace('"', '')

    @classmethod
    def load_personal_account(cls, account_number, password, name, address, national_id, email, username, phones, balance, account_type, activation, history):
        result = cls(name, address, national_id, email, username, password, list(str(phones).replace("'", "").split('-')))
        result.account_number = account_number
        result.balance = float(balance)
        result.set_account_type(account_type)
        result.account_activated = activation
        result.history = history
        return result


class BusinessAccount(PersonalAccount):
    def __init__(self, owner_account_number, name, address, national_id, email, username, password, *phones):
        super().__init__(name, address, national_id, email, username, password, *phones)
        self.owner_account_number = owner_account_number

    def set_account_type(self, account_type):
        self.account_type = account_type
        if account_type == 'Company':
            self.init_fees = 500
            self.max_monthly_output = 2000000
            self.min_balance = 10000
            self.max_balance = 0  # no limit
        elif account_type == 'Investment':
            self.init_fees = 1000
            self.max_monthly_output = 0  # no limit
            self.min_balance = 20000
            self.max_balance = 0  # no limit
        self.balance -= self.init_fees

    @classmethod
    def company_account(cls, owner_account_number, name, address, national_id, email, username, password, *phones):
        result = cls(owner_account_number, name, address, national_id, email, username, password, phones)
        result.set_account_type('Company')
        result.account_activated = True
        return result

    @classmethod
    def investment_account(cls, owner_account_number, name, address, national_id, email, username, password, *phones):
        result = cls(owner_account_number, name, address, national_id, email, username, password, phones)
        result.set_account_type('Investment')
        result.account_activated = True
        return result

    @classmethod
    def load_business_account(cls, owner_account_number, account_number, password, name, address, national_id, email, username, phones, balance, account_type, activation, history):
        result = cls(owner_account_number, name, address, national_id, email, username, password, list(str(phones).replace("'", "").split('-')))
        result.account_number = account_number
        result.balance = float(balance)
        result.set_account_type(account_type)
        result.account_activated = activation
        result.history = history
        return result


if __name__ == "__main__":
    # print(str(time()).replace('.', ''))
    personal1 = PersonalAccount.saving_account("ahmed", "cairo", "12345678901234", "ahmed@gmail.com", "ahmed_123", "123qweasd", "01234567890", "01111111111")
    personal2 = PersonalAccount.current_account("Ali", "Alex", "12345678551234", "Ali@gmail.com", "ali_xyz", "123456qwerty", "01234777890")

    print(personal1, '\n')
    print(personal2, '\n\n')

    business1 = BusinessAccount.company_account(personal1['account_number'], "company", "USA", "12345678900987", "comp@gmail.com", "compaX", "qwerty", "09876543212")
    business2 = BusinessAccount.investment_account(personal1['account_number'], "invest", "online", "345678909876543", "inva@gmail.com", "InvX", "qwertyX3", "097765435732")

    print(business1, '\n')
    print(business2)
