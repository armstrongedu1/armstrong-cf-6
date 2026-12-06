from customtkinter import set_appearance_mode, set_default_color_theme, set_widget_scaling
from customtkinter import CTk, CTkFrame, CTkEntry, CTkButton, CTkLabel, CTkRadioButton, CTkOptionMenu, CTkTextbox, CTkToplevel
from tkinter import messagebox, StringVar, IntVar
from tkinter.ttk import Style, Treeview as Table

set_appearance_mode("System")  # Modes: System, Dark, Light
set_default_color_theme("dark-blue")  # Themes: blue, dark-blue, green
set_widget_scaling(1)


class App(CTk):
    def __init__(self):
        super().__init__()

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
        self.personal_radio = CTkRadioButton(self.registration_frame, text="Personal", variable=self.radio_var, value=0)
        self.business_radio = CTkRadioButton(self.registration_frame, text="Business", variable=self.radio_var, value=1)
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
        self.insert_phone = CTkButton(self.registration_frame, text="Insert", height=35)
        self.delete_phone = CTkButton(self.registration_frame, text="Delete", height=35)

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
        self.refresh_button = CTkButton(self.sidebar_frame, text="Refresh", corner_radius=20, width=10, height=40)
        self.mode_menu = CTkOptionMenu(self.sidebar_frame, values=['System', 'Dark', 'Light'], command=self.change_mode)
        self.theme_menu = CTkOptionMenu(self.sidebar_frame, values=['80%', "90%", "100%", "110%", "120%"], command=self.change_scale)
        self.account_setting_button = CTkButton(self.sidebar_frame, text="Account Setting", height=35)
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
        self.operation_menu = CTkOptionMenu(self.main_frame, values=["Transfer", "Deposit", "Withdrew"], height=35)
        self.receiver_entry = CTkEntry(self.main_frame, placeholder_text="Receiver Identity", height=35)
        self.apply_button = CTkButton(self.main_frame, text="Apply", height=35)
        self.auto_transfer_button = CTkButton(self.main_frame, text="Auto Transfer", height=35)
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
        self.login_frame.grid_forget()
        self.sidebar_frame.grid(row=0, column=0, rowspan=3, columnspan=2, sticky='nsew')
        self.main_frame.grid(row=0, column=2, rowspan=3, columnspan=4, sticky='nsew')

    def to_registration(self):
        self.login_frame.grid_forget()
        self.registration_frame.grid(row=1, column=1, columnspan=4, sticky='nsew')

    def back_to_login(self):
        self.registration_frame.grid_forget()
        self.login_frame.grid(row=1, column=2, columnspan=2, sticky='nsew')

    def register_account(self):
        self.registration_frame.grid_forget()
        self.sidebar_frame.grid(row=0, column=0, rowspan=3, columnspan=2, sticky='nsew')
        self.main_frame.grid(row=0, column=2, rowspan=3, columnspan=4, sticky='nsew')

    def logout(self):
        self.sidebar_frame.grid_forget()
        self.main_frame.grid_forget()
        self.login_frame.grid(row=1, column=2, columnspan=2, sticky='nsew')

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
