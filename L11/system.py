from customer import PersonalAccount, BusinessAccount
from pandas import DataFrame, concat
from datetime import datetime
from cryptpandas import to_encrypted, read_encrypted
from cryptography.fernet import Fernet


class System:
    def __init__(self):
        self.personal_accounts = []
        self.business_accounts = []
        self.operations_history = []

        try:
            key_file = open('key_file.key', 'rb')
            self.key = key_file.read()
            key_file.close()
            self.import_data()
        except FileNotFoundError:
            self.personal_df = DataFrame(columns=['account_number', 'password', 'name', 'address', 'national_id', 'email', 'username', 'phones', 'balance', 'account_type', 'account_activated'])
            self.business_df = DataFrame(columns=['owner_account_number', 'account_number', 'password', 'name', 'address', 'national_id', 'email', 'username', 'phones', 'balance', 'account_type', 'account_activated'])
            self.operations_df = DataFrame(columns=['sender_account_number', 'sender_balance_before', 'sender_balance_after', 'operation', 'amount', 'subject', 'receiver_account_number', 'receiver_balance_before', 'receiver_balance_after', 'time'])

            self.key = Fernet.generate_key()
            with open('key_file.key', 'wb') as key_file:
                key_file.write(self.key)
                key_file.close()

            to_encrypted(self.personal_df, password=str(self.key), path='personal.crypt')
            to_encrypted(self.business_df, password=str(self.key), path='business.crypt')
            to_encrypted(self.operations_df, password=str(self.key), path='operations.crypt')

            # self.personal_df.to_csv('personal.csv', index=False)
            # self.business_df.to_csv('business.csv', index=False)
            # self.operations_df.to_csv('operations.csv', index=False)

    def add_account(self, *accounts):
        for account in accounts:
            repeated = self.is_repeated(account)
            if not repeated:
                if type(account) == PersonalAccount:
                    self.personal_accounts.append(account)
                    self.add_to_file([account['account_number'], account['password'], account['name'], account['address'], account['national_id'], account['email'], account['username'], str(account['phones'])[1:-1].replace(', ', '-'), account['balance'], account['account_type'], account['account_activated']], 'personal')
                elif type(account) == BusinessAccount:
                    self.business_accounts.append(account)
                    self.add_to_file([account['owner_account_number'], account['account_number'], account['password'], account['name'], account['address'], account['national_id'], account['email'], account['username'], str(account['phones'])[1:-1].replace(', ', '-'), account['balance'], account['account_type'], account['account_activated']], 'business')
            else:
                return repeated

    def is_repeated(self, new_account):
        for account in self.personal_accounts:
            if new_account['account_number'] == account['account_number']:
                return "Account Number"
            if new_account['national_id'] == account['national_id']:
                return "National ID"
            if new_account['email'] == account['email']:
                return "Email"
            if new_account['username'] == account['username']:
                return "Username"
            if set(new_account['phones']) & set(account['phones']):
                return "Phone"
        for account in self.business_accounts:
            if new_account['account_number'] == account['account_number']:
                return "Account Number"
            if new_account['national_id'] == account['national_id']:
                return "National ID"
            if new_account['email'] == account['email']:
                return "Email"
            if new_account['username'] == account['username']:
                return "Username"
            if set(new_account['phones']) & set(account['phones']):
                return "Phone"

    def get_account(self, identity, account_type='all'):
        if account_type in ['all', 'personal']:
            for account in self.personal_accounts:
                if identity in [account['account_number'], account['national_id'], account['email'], account['username']] + account['phones']:
                    return account
        if account_type in ['all', 'business']:
            for account in self.business_accounts:
                if identity in [account['account_number'], account['national_id'], account['email'], account['username']] + account['phones']:
                    return account

    def add_operation(self, sender_identity, operation, amount, subject, receiver_identity):
        # ops: transfer, withdraw, deposit
        # transfer: sender and receiver
        # withdraw: sender only
        # deposit : receiver only

        try:
            amount = round(float(amount), 2)
        except ValueError:
            return "Amount should be numeric"

        sender, receiver = None, None
        sender_balance_before, receiver_balance_before = 0, 0
        sender_total_output_per_month = 0

        if operation in ['Transfer', 'Withdraw']:
            sender = self.get_account(sender_identity)
            if not sender:
                return "Sender not found"
            sender_balance_before = sender['balance']
            for record in sender['history']:
                if record[0] == sender['account_number'] and str(datetime.now())[0:7] == str(record[7])[0:7]:
                    sender_total_output_per_month += float(record[4])

        if operation in ['Transfer', 'Deposit']:
            receiver = self.get_account(receiver_identity)
            if not receiver:
                return "Receiver not found"
            receiver_balance_before = receiver['balance']

        if sender and receiver:
            if (amount <= sender_balance_before) \
                    and ((sender_balance_before - amount) >= sender['min_balance']) \
                    and ((sender_total_output_per_month + amount) <= sender['max_monthly_output'] or sender['max_monthly_output'] == 0) \
                    and ((receiver_balance_before + amount) <= receiver['max_balance'] or receiver['max_balance'] == 0):
                sender.add_operation(sender['account_number'], operation, amount, subject, receiver['account_number'])
                receiver.add_operation(sender['account_number'], operation, amount, subject, receiver['account_number'])
            else:
                return "amount should be less than balance\nremember, you must have minimum balance\nremember, you have limited output per month\nPerhaps one of these reasons caused the failure of the process\nOr maybe because of a mistake on the part of the receiver"

        elif sender:
            if (amount <= sender_balance_before) \
                    and ((sender_balance_before - amount) >= sender['min_balance']) \
                    and ((sender_total_output_per_month + amount) <= sender['max_monthly_output'] or sender['max_monthly_output'] == 0):
                sender.add_operation(sender['account_number'], operation, amount, subject, None)
            else:
                return "amount should be less than balance\nremember, you must have minimum balance\nremember, you have limited output per month\nPerhaps one of these reasons caused the failure of the process"

        elif receiver:
            if (receiver_balance_before + amount) <= receiver['max_balance'] or receiver['max_balance'] == 0:
                receiver.add_operation(None, operation, amount, subject, receiver['account_number'])
            else:
                return "failure of the process because of a mistake on the part of the receiver"

        sender_balance_after = sender['balance'] if sender else 0
        receiver_balance_after = receiver['balance'] if receiver else 0

        if sender:
            self.update_customer(sender['account_number'], balance=sender_balance_after)
        if receiver:
            self.update_customer(receiver['account_number'], balance=receiver_balance_after)

        record = (
            sender['account_number'] if sender else None,
            sender_balance_before,
            sender_balance_after,
            operation,
            amount,
            subject,
            receiver['account_number'] if receiver else None,
            receiver_balance_before,
            receiver_balance_after,
            datetime.now()
        )
        self.operations_history.append(record)
        self.add_to_file(list(record), 'operations')

    def import_data(self):
        # self.personal_df = read_csv('personal.csv')
        # self.business_df = read_csv('business.csv')
        # self.operations_df = read_csv('operations.csv')
        self.personal_df = read_encrypted(path='personal.crypt', password=str(self.key))
        self.business_df = read_encrypted(path='business.crypt', password=str(self.key))
        self.operations_df = read_encrypted(path='operations.crypt', password=str(self.key))

        for _, account in self.personal_df.iterrows():
            account_history = concat([self.operations_df[self.operations_df['sender_account_number'] == account[0]], self.operations_df[self.operations_df['receiver_account_number'] == account[0]]]).sort_values(by='time')
            history = []
            for _, record in account_history.iterrows():
                if account[0] == record['sender_account_number']:
                    history.append((record['sender_account_number'], record['sender_balance_before'], record['sender_balance_after'], record['operation'], record['amount'], record['subject'], record['receiver_account_number'], record['time']))
                if account[0] == record['receiver_account_number']:
                    history.append((record['sender_account_number'], record['receiver_balance_before'], record['receiver_balance_after'], record['operation'], record['amount'], record['subject'], record['receiver_account_number'], record['time']))
            new_account = PersonalAccount.load_personal_account(account[0], account[1], account[2], account[3], account[4], account[5], account[6], account[7], account[8], account[9], account[10], history)
            self.personal_accounts.append(new_account)

        for _, account in self.business_df.iterrows():
            account_history = concat([self.operations_df[self.operations_df['sender_account_number'] == account[0]], self.operations_df[self.operations_df['receiver_account_number'] == account[0]]]).sort_values(by='time')
            history = []
            for _, record in account_history.iterrows():
                if account[0] == record['sender_account_number']:
                    history.append((record['sender_account_number'], record['sender_balance_before'], record['sender_balance_after'], record['operation'], record['amount'], record['subject'], record['receiver_account_number'], record['time']))
                if account[0] == record['receiver_account_number']:
                    history.append((record['sender_account_number'], record['receiver_balance_before'], record['receiver_balance_after'], record['operation'], record['amount'], record['subject'], record['receiver_account_number'], record['time']))
            new_account = BusinessAccount.load_business_account(account[0], account[1], account[2], account[3], account[4], account[5], account[6], account[7], account[8], account[9], account[10], account[11], history)
            self.business_accounts.append(new_account)

        for _, record in self.operations_df.iterrows():
            self.operations_history.append(tuple(record[:]))

    def add_to_file(self, record: list, file: str):
        # dataframe = read_csv(file + '.csv')
        dataframe = read_encrypted(path=file + '.crypt', password=str(self.key))
        dataframe.loc[len(dataframe)] = record
        to_encrypted(dataframe, password=str(self.key), path=file + '.crypt')
        # dataframe.to_csv(file + '.csv', index=False)

    def update_customer(self, account_number, **kwargs):
        file = None
        if self.get_account(account_number, 'personal'):
            file = 'personal'
        elif self.get_account(account_number, 'business'):
            file = 'business'

        # dataframe = read_csv(file + '.csv')
        dataframe = read_encrypted(path=file + '.crypt', password=str(self.key))

        for kwarg in kwargs:
            dataframe.loc[(dataframe['account_number'] == account_number), kwarg] = kwargs.get(kwarg)

        to_encrypted(dataframe, password=str(self.key), path=file + '.crypt')
        # dataframe.to_csv(file + '.csv', index=False)


if __name__ == "__main__":
    # personal1 = PersonalAccount.saving_account('ahmed', 'location a', '5354644290', 'ahmed@gmail', 'hamada', 'AAssDDff_99', '01239384757', '01084895786')
    # personal2 = PersonalAccount.saving_account('aly', 'location d', '5246544290', 'aly@gmail', 'aly', 'QQwwDDrr_88', '01536754757')
    # personal3 = PersonalAccount.current_account('tarek', 'location b', '5454874290', 'tarek@gmail', 'tarek', 'ZZZ xxx_77', '01187685786')
    # personal4 = PersonalAccount.current_account('nour', 'location c', '5754222290', 'nour@gmail', 'nour', 'QaZwSx@34', '01622384757', '01744495786')
    #
    # business1 = BusinessAccount.company_account(personal1['account_number'], "united company", "USA", "12345678900987", "comp@gmail.com", "compX", "qwerty", "09876543212")
    # business2 = BusinessAccount.investment_account(personal3['account_number'], "world invest", "online", "345678909876543", "inva@gmail.com", "InvX", "qwertyX3", "097765435732")
    #
    # system = System()
    # system.add_account(personal1, personal2, personal3, personal4, business1, business2)
    #
    # print(system.get_account('aly'))
    #
    # system.add_operation(None, 'deposit', 5000, None, personal1['account_number'])
    # system.add_operation(None, 'deposit', 3000, None, personal2['account_number'])
    # system.add_operation(None, 'deposit', 2000, None, personal3['account_number'])
    # system.add_operation(None, 'deposit', 4000, None, personal4['account_number'])
    #
    # print(system.get_account('aly'))
    #
    # system.add_operation(personal1['account_number'], 'withdraw', 1000, None, None)
    # system.add_operation(personal3['account_number'], 'withdraw', 1000, None, None)
    #
    # print(system.get_account('aly'))
    #
    # system.add_operation(personal2['account_number'], 'transfer', 1200, "Salary", personal1['account_number'])
    # system.add_operation(personal4['account_number'], 'transfer', 1300, "Free lance", personal3['account_number'])
    #
    # print(system.get_account('aly'))

    system = System()
    print(str(system.personal_accounts)[1:-1].replace(', ', '\n\n'))
