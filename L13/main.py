from customtkinter import set_appearance_mode, set_default_color_theme, set_widget_scaling
from customtkinter import CTk, CTkFrame, CTkEntry, CTkButton, CTkLabel, CTkRadioButton, CTkOptionMenu, CTkTextbox, CTkToplevel
from tkinter import messagebox, StringVar, IntVar
from tkinter.ttk import Style, Treeview as Table

from re import fullmatch

from system import System
from customer import PersonalAccount, BusinessAccount

set_appearance_mode("System")  # Modes: System, Dark, Light
set_default_color_theme("dark-blue")  # Themes: blue, dark-blue, green
set_widget_scaling(1)


class App(CTk):
    def __init__(self):
        super().__init__()

        self.system = System()
        self.logged_account = None
        print(str(self.system.personal_accounts)[1:-1].replace(', ', '\n\n'))

        # configure window
        self.title("Digital Wallet")
        self.state("zoomed")

        # configure grid layout to make a rows and columns stretchable
        self.grid_rowconfigure((0, 1, 2), weight=1)
        self.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1)
        # ======================================================================================================================================

        self.login_frame = CTkFrame(self, corner_radius=10)
        self.login_frame.grid(row=1, column=2, columnspan=2, sticky='nsew')

        self.login_frame.grid_rowconfigure((0, 1, 2), weight=1)
        self.login_frame.grid_columnconfigure((0, 1), weight=1)

        self.identity_entry = CTkEntry(self.login_frame, placeholder_text="Identity (Account number / Email / User name / Phone)", height=35)
        self.identity_entry.grid(row=0, column=0, columnspan=2, padx=50, pady=(15, 0), sticky='ew')

        self.password_entry = CTkEntry(self.login_frame, placeholder_text="Password", show='*', height=35)
        self.password_entry.grid(row=1, column=0, columnspan=2, padx=50, stick='ew')

        self.login_button = CTkButton(self.login_frame, text="Login", height=35, command=self.login)
        self.login_button.grid(row=2, column=0, padx=(50, 10), pady=(0, 15), sticky='ew')

        self.to_registration_button = CTkButton(self.login_frame, text="Register", height=35, command=self.to_registration)
        self.to_registration_button.grid(row=2, column=1, padx=(10, 50), pady=(0, 15), sticky='ew')
        # ======================================================================================================================================

        self.registration_frame = CTkFrame(self, corner_radius=10)
        self.registration_frame.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight=1)
        self.registration_frame.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1)

        self.name_entry = CTkEntry(self.registration_frame, placeholder_text="Full Name", height=35)
        self.address_entry = CTkEntry(self.registration_frame, placeholder_text="Address", height=35)
        self.national_id_entry = CTkEntry(self.registration_frame, placeholder_text="National ID", height=35)
        self.email_entry = CTkEntry(self.registration_frame, placeholder_text="Email", height=35)
        self.username_entry = CTkEntry(self.registration_frame, placeholder_text="Username", height=35)
        self.reg_password_entry = CTkEntry(self.registration_frame, placeholder_text="Password", show='*', height=35)
        self.reg_password_confirm_entry = CTkEntry(self.registration_frame, placeholder_text="Password Confirmation", show='*', height=35)

        self.name_entry.grid(row=0, column=0, columnspan=2, padx=(20, 10), stick='ew')
        self.address_entry.grid(row=0, column=2, columnspan=2, padx=(10, 10), stick='ew')
        self.national_id_entry.grid(row=1, column=0, columnspan=2, padx=(20, 10), stick='ew')
        self.email_entry.grid(row=2, column=0, columnspan=2, padx=(20, 10), stick='ew')
        self.username_entry.grid(row=3, column=0, columnspan=2, padx=(20, 10), stick='ew')
        self.reg_password_entry.grid(row=4, column=0, columnspan=2, padx=(20, 10), stick='ew')
        self.reg_password_confirm_entry.grid(row=4, column=2, columnspan=2, padx=(10, 10), stick='ew')

        self.radio_var = IntVar(value=0)
        self.personal_radio = CTkRadioButton(self.registration_frame, text="Personal", variable=self.radio_var, value=0, command=self.change_account_type_menu)
        self.business_radio = CTkRadioButton(self.registration_frame, text="Business", variable=self.radio_var, value=1, command=self.change_account_type_menu)
        self.acc_type_menu = CTkOptionMenu(self.registration_frame, values=['Saving Account', 'Current Account'], height=35)
        self.acc_owner_entry = CTkEntry(self.registration_frame, placeholder_text="Owner Identity", height=35)

        self.personal_radio.grid(row=1, column=2, columnspan=2, padx=(30, 10), sticky='w')
        self.business_radio.grid(row=1, column=2, columnspan=2, padx=(10, 10), sticky='e')
        self.acc_type_menu.grid(row=2, column=2, columnspan=2, padx=(10, 10), sticky='ew')
        self.acc_owner_entry.grid(row=3, column=2, columnspan=2, padx=(10, 10), sticky='ew')

        style = Style()
        style.configure("style.Treeview", font=("Helvetica", 14))
        style.configure("style.Treeview.Heading", font=("Helvetica", 14, 'bold'))
        self.phones_table = Table(self.registration_frame, style='style.Treeview', columns=('phone',), show='headings', height=5)
        self.phones_table.heading("phone", text="Phone Number", anchor="center")
        self.phones_table.column("phone", anchor="center")
        self.phone_entry = CTkEntry(self.registration_frame, placeholder_text="New Phone Number", height=35)
        self.insert_phone = CTkButton(self.registration_frame, text="Insert", height=35, command=self.insert_phone)
        self.delete_phone = CTkButton(self.registration_frame, text="Delete", height=35, command=self.delete_phone)

        self.phones_table.grid(row=0, column=4, rowspan=3, columnspan=2, padx=(10, 20), pady=20, sticky='nsew')
        self.phone_entry.grid(row=3, column=4, columnspan=2, padx=(10, 20), sticky='ew')
        self.insert_phone.grid(row=4, column=4, columnspan=2, padx=(10, 5), sticky='w')
        self.delete_phone.grid(row=4, column=4, columnspan=2, padx=(5, 20), sticky='e')

        self.back_button = CTkButton(self.registration_frame, text="Back", height=35, command=self.back_to_login)
        self.registration_button = CTkButton(self.registration_frame, text="Register", height=35, command=self.register_account)

        self.back_button.grid(row=5, column=1, columnspan=2, padx=(0, 10), pady=(0, 10), sticky='ew')
        self.registration_button.grid(row=5, column=3, columnspan=2, padx=(10, 0), pady=(0, 10), sticky='ew')
        # ======================================================================================================================================

        self.sidebar_frame = CTkFrame(self, corner_radius=0)
        self.sidebar_frame.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight=1)
        self.sidebar_frame.grid_columnconfigure((0, 1, 2), weight=1)

        self.balance_label = CTkLabel(self.sidebar_frame, text="0 $", font=('Helvetica', 50))
        self.account_number = StringVar(value="1234-5678-9012-3456")
        self.account_number_entry = CTkEntry(self.sidebar_frame, textvariable=self.account_number, font=('Helvetica', 18), state="readonly", justify="center", height=35)
        self.refresh_button = CTkButton(self.sidebar_frame, text="Refresh", corner_radius=20, width=10, height=40, command=self.refresh)
        self.mode_menu = CTkOptionMenu(self.sidebar_frame, values=['System', 'Dark', 'Light'], command=self.change_mode)
        self.theme_menu = CTkOptionMenu(self.sidebar_frame, values=['80%', "90%", "100%", "110%", "120%"], command=self.change_scale)
        self.account_setting_button = CTkButton(self.sidebar_frame, text="Account Setting", height=35, command=self.account_setting)
        self.logout_button = CTkButton(self.sidebar_frame, text="Logout", height=35, command=self.logout)

        self.balance_label.grid(row=1, column=0, columnspan=3, sticky='new')
        self.account_number_entry.grid(row=1, column=1, sticky='sew')
        self.refresh_button.grid(row=2, column=1, sticky='s')
        self.mode_menu.grid(row=3, column=1, rowspan=2, sticky='ew')
        self.theme_menu.grid(row=3, column=1, rowspan=2, pady=(75, 0), sticky='ew')
        self.account_setting_button.grid(row=5, column=0, columnspan=3, padx=20, pady=(0, 70), sticky='sew')
        self.logout_button.grid(row=5, column=0, columnspan=3, padx=20, pady=(0, 20), sticky='sew')

        # ==========================================================================================================================================

        self.main_frame = CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight=1)
        self.main_frame.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1)

        self.subject_entry = CTkEntry(self.main_frame, placeholder_text="Operation Subject", height=35)
        self.amount_entry = CTkEntry(self.main_frame, placeholder_text="Amount", height=35)
        self.operation_menu = CTkOptionMenu(self.main_frame, values=["Transfer", "Deposit", "Withdrew"], height=35, command=self.change_operation)
        self.receiver_entry = CTkEntry(self.main_frame, placeholder_text="Receiver Identity", height=35)
        self.apply_button = CTkButton(self.main_frame, text="Apply", height=35, command=self.apply)
        self.auto_transfer_button = CTkButton(self.main_frame, text="Auto Transfer", height=35, command=self.auto_load)
        self.history_textbox = CTkTextbox(self.main_frame, font=("Helvetica", 16), state="disabled")

        self.subject_entry.grid(row=1, column=0, columnspan=5, padx=(20, 0), sticky='new')
        self.amount_entry.grid(row=1, column=0, columnspan=2, padx=(20, 0), sticky='sew')
        self.operation_menu.grid(row=1, column=2, padx=(20, 0), sticky='sew')
        self.receiver_entry.grid(row=1, column=3, columnspan=2, padx=(20, 0), sticky='sew')
        self.apply_button.grid(row=1, column=5, padx=20, sticky='nsew')
        self.auto_transfer_button.grid(row=2, column=5, padx=20, sticky='ew')
        self.history_textbox.grid(row=3, column=0, rowspan=3, columnspan=6, padx=20, pady=(0, 20), sticky='nsew')

        # ==========================================================================================================================================

    def login(self):
        identity = self.identity_entry.get().lower()
        password = self.password_entry.get()

        account = self.system.get_account(identity)

        if account:
            if password == account['password']:
                self.logged_account = account
                self.password_entry.delete(0, 'end')
                self.login_frame.grid_forget()
                self.sidebar_frame.grid(row=0, column=0, rowspan=3, columnspan=2, sticky='nsew')
                self.main_frame.grid(row=0, column=2, rowspan=3, columnspan=4, sticky='nsew')

                self.balance_label.configure(text=str(round(self.logged_account['balance'], 2)) + ' $')
                self.account_number.set(self.logged_account['account_number'])

                self.history_textbox.configure(state="normal")
                for record in self.logged_account['history']:
                    op = "- "
                    op += "" if record[5] in ["", "None", None] else (str(record[5]) + ': ')  # subject
                    op += str(record[3]) + " operation "  # operation
                    op += "from you " if record[0] == self.logged_account['account_number'] else ("" if record[0] in ["", "None", None] else (str(record[0]) + ' '))  # sender
                    op += "by amount of \"" + str(record[4]) + "$\" "
                    op += "to you " if record[6] == self.logged_account['account_number'] else ("" if record[6] in ["", "None", None] else ("to " + str(record[6]) + ' '))  # receiver
                    op += "at time \"" + str(record[7]).split('.')[0] + "\""
                    op += "\n  Balance (before/after) =(" + str(record[1]) + "/" + str(record[2]) + ")\n"
                    self.history_textbox.insert("end", op)
                self.history_textbox.configure(state="disabled")
            else:
                messagebox.showerror("Login Fail", "Wrong Password!")
        else:
            messagebox.showerror("Login Fail", "Wrong Account!")

    def refresh(self):
        account = self.system.get_account(self.logged_account['account_number'])
        self.logged_account = account
        self.balance_label.configure(text=str(round(self.logged_account['balance'], 2)) + ' $')
        self.subject_entry.delete(0, 'end')
        self.amount_entry.delete(0, 'end')
        self.receiver_entry.delete(0, 'end')

        self.history_textbox.configure(state="normal")
        self.history_textbox.delete('1.0', 'end')
        for record in self.logged_account['history']:
            op = "- "
            op += "" if record[5] in ["", "None", None] else (str(record[5]) + ': ')  # subject
            op += str(record[3]) + " operation "  # operation
            op += "from you " if record[0] == self.logged_account['account_number'] else ("" if record[0] in ["", "None", None] else (str(record[0]) + ' '))  # sender
            op += "by amount of \"" + str(record[4]) + "$\" "
            op += "to you " if record[6] == self.logged_account['account_number'] else ("" if record[6] in ["", "None", None] else ("to " + str(record[6]) + ' '))  # receiver
            op += "at time \"" + str(record[7]).split('.')[0] + "\""
            op += "\n  Balance (before/after) =(" + str(record[1]) + "/" + str(record[2]) + ")\n"
            self.history_textbox.insert("end", op)
        self.history_textbox.configure(state="disabled")

    def apply(self):
        msg_result = messagebox.askquestion("Apply Transfer", "Are you sure ?")
        if msg_result == "yes":
            result = False
            if self.operation_menu.get() == "Transfer":
                result = self.system.add_operation(self.logged_account['account_number'], self.operation_menu.get(), self.amount_entry.get(), self.subject_entry.get(), self.receiver_entry.get())
            elif self.operation_menu.get() == "Withdraw":
                result = self.system.add_operation(self.logged_account['account_number'], self.operation_menu.get(), self.amount_entry.get(), self.subject_entry.get(), None)
            elif self.operation_menu.get() == "Deposit":
                result = self.system.add_operation(None, self.operation_menu.get(), self.amount_entry.get(), self.subject_entry.get(), self.logged_account['account_number'])

            if not result:
                messagebox.showinfo("Operation success", "Operation Done")
                self.refresh()
            else:
                messagebox.showerror("Operation failed", result)

    def change_operation(self, _):
        if self.operation_menu.get() in ['Deposit', 'Withdraw']:
            self.subject_entry.delete(0, 'end')
            self.receiver_entry.delete(0, 'end')
            self.subject_entry.configure(state='disabled')
            self.receiver_entry.configure(state='disabled')
        else:
            self.subject_entry.configure(state='normal')
            self.receiver_entry.configure(state='normal')

    def to_registration(self):
        self.login_frame.grid_forget()
        self.registration_frame.grid(row=1, column=1, columnspan=4, sticky='nsew')

    def back_to_login(self):
        self.registration_frame.grid_forget()
        self.login_frame.grid(row=1, column=2, columnspan=2, sticky='nsew')

    def register_account(self):
        name_pattern = r"[A-Za-z]+( [A-Za-z]+)*"
        address_pattern = r"[A-Za-z0-9,\-\s\.]*"
        national_id_pattern = r"[1-9]{1}[0-9]{13}"
        email_pattern = r"([A-Za-z0-9]+[.-_])*[A-Za-z0-9]+@[A-Za-z0-9-]+(\.[A-Z|a-z]{2,})+"
        username_pattern = r"([A-Za-z0-9]+[.-_])*[A-Za-z0-9]+"
        password_pattern = r"(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[!@#$%^&*()_ ])[A-Za-z\d!@#$%^&*()_ ]{8,}"

        if not fullmatch(name_pattern, self.name_entry.get()):
            messagebox.showerror("RegExp Error", "Wrong name format")
            return
        if not fullmatch(address_pattern, self.address_entry.get()):
            messagebox.showerror("RegExp Error", "Wrong address format")
            return
        if not fullmatch(national_id_pattern, self.national_id_entry.get()):
            messagebox.showerror("RegExp Error", "Wrong national id format")
            return
        if not fullmatch(email_pattern, self.email_entry.get()):
            messagebox.showerror("RegExp Error", "Wrong email format")
            return
        if not fullmatch(username_pattern, self.username_entry.get()):
            messagebox.showerror("RegExp Error", "Wrong username format")
            return
        if not fullmatch(password_pattern, self.reg_password_entry.get()):
            messagebox.showerror("RegExp Error", "Wrong password format")
            return
        if not self.reg_password_entry.get() == self.reg_password_confirm_entry.get():
            messagebox.showerror("Confirmation Error", "Password not match")
            return

        owner_account_number = None
        if self.radio_var.get() == 1:  # Business Account
            owner = self.system.get_account(self.acc_owner_entry.get(), 'personal')
            if owner:
                owner_account_number = owner['account_number']
            else:
                messagebox.showerror("Error", "Owner identity not found")
                return

        phones = []
        for child in self.phones_table.get_children():
            phones.append(self.phones_table.item(child)['text'])
        if not phones:
            messagebox.showerror("Missing information", "please insert at least one phone number")
            return

        new_account = None
        if self.acc_type_menu.get() == "Saving Account":
            new_account = PersonalAccount.saving_account(self.name_entry.get(), self.address_entry.get(), self.national_id_entry.get(), self.email_entry.get().lower(), self.username_entry.get().lower(), self.reg_password_entry.get(), *phones)
        if self.acc_type_menu.get() == "Current Account":
            new_account = PersonalAccount.current_account(self.name_entry.get(), self.address_entry.get(), self.national_id_entry.get(), self.email_entry.get().lower(), self.username_entry.get().lower(), self.reg_password_entry.get(), *phones)
        if self.acc_type_menu.get() == "Company Account":
            new_account = BusinessAccount.company_account(owner_account_number, self.name_entry.get(), self.address_entry.get(), self.national_id_entry.get(), self.email_entry.get().lower(), self.username_entry.get().lower(), self.reg_password_entry.get(), *phones)
        if self.acc_type_menu.get() == "Investment Account":
            new_account = BusinessAccount.investment_account(owner_account_number, self.name_entry.get(), self.address_entry.get(), self.national_id_entry.get(), self.email_entry.get().lower(), self.username_entry.get().lower(), self.reg_password_entry.get(), *phones)

        print(new_account)

        result = self.system.add_account(new_account)

        if result:
            messagebox.showerror("Repeated identity", f"the {result} is repeated before")
            return
        else:
            self.registration_frame.grid_forget()
            self.sidebar_frame.grid(row=0, column=0, rowspan=3, columnspan=2, sticky='nsew')
            self.main_frame.grid(row=0, column=2, rowspan=3, columnspan=4, sticky='nsew')

            self.logged_account = new_account
            self.balance_label.configure(text=str(self.logged_account['balance']) + ' $')
            self.account_number.set(self.logged_account['account_number'])

            self.name_entry.delete(0, 'end')
            self.address_entry.delete(0, 'end')
            self.national_id_entry.delete(0, 'end')
            self.email_entry.delete(0, 'end')
            self.username_entry.delete(0, 'end')
            self.reg_password_entry.delete(0, 'end')
            self.reg_password_confirm_entry.delete(0, 'end')
            self.acc_owner_entry.delete(0, 'end')
            for child in self.phones_table.get_children():
                self.phones_table.delete(child)

    def change_account_type_menu(self):
        option = StringVar()
        if self.radio_var.get() == 0:
            option.set("Saving Account")
            self.acc_type_menu.configure(values=['Saving Account', 'Current Account'], variable=option)
            self.acc_owner_entry.delete(0, 'end')
            self.acc_owner_entry.configure(state='disabled')
        elif self.radio_var.get() == 1:
            option.set("Company Account")
            self.acc_type_menu.configure(values=['Company Account', 'Investment Account'], variable=option)
            self.acc_owner_entry.configure(state='normal', placeholder_text="Owner Identity")

    def insert_phone(self):
        phone_pattern = r"^(\+\d{1,2})?\d{11}"
        if fullmatch(phone_pattern, self.phone_entry.get()):
            phones = []
            for child in self.phones_table.get_children():
                phones.append(self.phones_table.item(child)["text"])
            if not self.phone_entry.get() in phones:
                self.phones_table.insert('', 'end', text=self.phone_entry.get(), values=(self.phone_entry.get(),))
                self.phone_entry.delete(0, 'end')
            else:
                messagebox.showerror("Repeated", "you insert this number before")
                return
        else:
            messagebox.showerror("RegExp Error", "wrong phone format")
            return

    def delete_phone(self):
        selected = self.phones_table.selection()
        if selected:
            selected = selected[0]
            self.phones_table.delete(selected)

    def logout(self):
        result = messagebox.askquestion("Logout", "Confirm logout ?")
        if result == "yes":
            self.subject_entry.delete(0, 'end')
            self.amount_entry.delete(0, 'end')
            self.receiver_entry.delete(0, 'end')

            self.history_textbox.configure(state='normal')
            self.history_textbox.delete('1.0', 'end')
            self.history_textbox.configure(state='disabled')

            self.sidebar_frame.grid_forget()
            self.main_frame.grid_forget()
            self.login_frame.grid(row=1, column=2, columnspan=2, sticky='nsew')

    def auto_load(self):
        auto_load_window = CTkToplevel()
        width = self.winfo_screenwidth()
        height = self.winfo_screenheight()
        auto_load_window.geometry(f"{int(width * 0.75)}x{int(height * 0.75)}")

        auto_load_window.grid_columnconfigure((0, 1, 2, 3, 4, 5), weight=1)
        auto_load_window.grid_rowconfigure((0, 1, 2, 3, 4, 5), weight=1)

        path_entry = CTkEntry(auto_load_window, placeholder_text="CSV File path, columns[receiver account identity, amount, subject]", height=35)
        path_entry.grid(row=0, column=0, columnspan=5, padx=(20, 10), sticky='ew')
        browse_button = CTkButton(auto_load_window, text="Browse", height=35)
        browse_button.grid(row=0, column=5, padx=(10, 20), sticky='ew')

        style = Style()
        style.configure("style.Treeview", font=('Helvetica', 12))  # Modify the font of the body
        style.configure("style.Treeview.Heading", font=('Helvetica', 14, 'bold'))  # Modify the font of the headings

        transfers_table = Table(auto_load_window, style="style.Treeview", columns=('identity', 'amount', 'subject'), show='headings')
        transfers_table.heading("identity", text="Receiver Account Identity", anchor="center")
        transfers_table.heading("amount", text="Amount", anchor="center")
        transfers_table.heading("subject", text="Subject", anchor="center")
        transfers_table.grid(row=1, column=0, rowspan=4, columnspan=6, padx=20, pady=(10, 20), sticky="nsew")

        confirm_button = CTkButton(auto_load_window, text="Confirm", height=35)
        confirm_button.grid(row=5, column=2, columnspan=3, sticky='ew')

    def account_setting(self):
        account_setting_window = CTkToplevel()
        width = self.winfo_screenwidth()
        height = self.winfo_screenheight()
        account_setting_window.geometry(f"{int(width * 0.75)}x{int(height * 0.6)}")

        account_setting_window.grid_columnconfigure((0, 1, 2,), weight=1)
        account_setting_window.grid_rowconfigure((0, 1, 2, 3, 4), weight=1)

        name_entry = CTkEntry(account_setting_window, placeholder_text="Name", height=35)
        name_entry.grid(row=0, column=0, padx=(20, 10), sticky="ew")
        address_entry = CTkEntry(account_setting_window, placeholder_text="Address", height=35)
        address_entry.grid(row=0, column=1, padx=(10, 10), sticky="ew")

        national_id_entry = CTkEntry(account_setting_window, placeholder_text="National ID", height=35)
        national_id_entry.grid(row=1, column=0, padx=(20, 10), sticky="ew")
        email_entry = CTkEntry(account_setting_window, placeholder_text="Email", height=35)
        email_entry.grid(row=2, column=0, padx=(20, 10), sticky="ew")
        username_entry = CTkEntry(account_setting_window, placeholder_text="Username", height=35)
        username_entry.grid(row=3, column=0, padx=(20, 10), sticky="ew")

        radio_var = IntVar(value=0)
        personal_radio = CTkRadioButton(account_setting_window, text='Personal', variable=radio_var, value=0)
        personal_radio.grid(row=1, column=1, padx=(30, 10), sticky='w')
        business_radio = CTkRadioButton(account_setting_window, text='Business', variable=radio_var, value=1)
        business_radio.grid(row=1, column=1, padx=(10, 10), sticky='e')
        acc_type_menu = CTkOptionMenu(account_setting_window, values=["Value 1", "Value 2", "Value 3"], height=35)
        acc_type_menu.grid(row=2, column=1, padx=(10, 10), sticky='ew')
        acc_owner_entry = CTkEntry(account_setting_window, placeholder_text="Owner identity", height=35)
        acc_owner_entry.grid(row=3, column=1, padx=(10, 10), sticky="ew")

        style = Style()
        style.configure("style.Treeview", font=('Helvetica', 12))  # Modify the font of the body
        style.configure("style.Treeview.Heading", font=('Helvetica', 14, 'bold'))  # Modify the font of the headings

        phones_table = Table(account_setting_window, style="style.Treeview", columns=('phone',), show='headings')
        phones_table.heading("phone", text="Phone Numbers", anchor="center")
        phones_table.grid(row=0, column=2, rowspan=3, padx=(10, 20), pady=(20, 20), sticky="nsew")
        phone_entry = CTkEntry(account_setting_window, placeholder_text="New Phone number", height=35)
        phone_entry.grid(row=3, column=2, padx=(10, 20), sticky="ew")
        add_phone_button = CTkButton(account_setting_window, text="Add", height=35)
        add_phone_button.grid(row=4, column=2, padx=(10, 5), sticky='w')
        del_phone_button = CTkButton(account_setting_window, text="Delete", height=35)
        del_phone_button.grid(row=4, column=2, padx=(5, 20), sticky='e')

        update_info_button = CTkButton(account_setting_window, text="Update", height=35)
        update_info_button.grid(row=4, column=0, columnspan=2, padx=(10, 10), sticky='ew')

    @staticmethod
    def change_mode(mode):
        set_appearance_mode(mode)

    @staticmethod
    def change_scale(scale):
        scale = float(int(scale.replace("%", "")) / 100)
        set_widget_scaling(scale)


if __name__ == "__main__":
    app = App()
    app.mainloop()
