import re
from typing import Final, Literal


class BankingLocators:  # pylint: disable=too-few-public-methods
    # ── Shared roles ───────────────────────────────────────────────────────────
    BUTTON_ROLE: Final[Literal["button"]] = "button"
    HEADING_ROLE: Final[Literal["heading"]] = "heading"
    OPTION_ROLE: Final[Literal["option"]] = "option"

    # ── Login page ─────────────────────────────────────────────────────────────
    CUSTOMER_LOGIN_BTN_NAME: Final[str] = "Customer Login"
    BANK_MANAGER_LOGIN_BTN_NAME: Final[str] = "Bank Manager Login"

    CUSTOMER_SELECT: Final[str] = 'select[ng-model="custId"]'
    CUSTOMER_OPTION: Final[str] = 'select[ng-model="custId"] option:not([value=""])'
    CUSTOMER_LOGIN_SUBMIT_NAME: Final[str] = "Login"

    # ── Customer dashboard ─────────────────────────────────────────────────────
    WELCOME_GREETING: Final[re.Pattern[str]] = re.compile(
        r"Welcome\s+\w+", re.IGNORECASE
    )
    LOGOUT_BTN_NAME: Final[str] = "Logout"

    # Account selection and balance
    ACCOUNT_SELECT: Final[str] = 'select[ng-model="accountNo"]'
    BALANCE_SPAN: Final[str] = ".center strong.ng-binding:nth-child(2)"

    # Transaction tab buttons
    TRANSACTIONS_BTN_NAME: Final[str] = "Transactions"
    DEPOSIT_BTN_NAME: Final[str] = "Deposit"
    WITHDRAWL_BTN_NAME: Final[str] = "Withdrawl"

    # Deposit / Withdrawal form
    AMOUNT_INPUT: Final[str] = 'input[ng-model="amount"]'
    DEPOSIT_SUBMIT_BTN_NAME: Final[str] = "Deposit"
    WITHDRAW_SUBMIT_BTN_NAME: Final[str] = "Withdraw"

    # Result message shown after deposit / withdrawal
    TRANSACTION_MSG: Final[str] = 'span.error'

    # Transaction history table rows
    TRANSACTION_ROWS: Final[str] = 'table.table tbody tr'

    # ── Bank Manager ────────────────────────────────────────────────────────────
    ADD_CUSTOMER_BTN_NAME: Final[str] = "Add Customer"
    OPEN_ACCOUNT_BTN_NAME: Final[str] = "Open Account"
    CUSTOMERS_BTN_NAME: Final[str] = "Customers"
    HOME_BTN_NAME: Final[str] = "Home"

    # Open Account form
    OPEN_ACCOUNT_CUSTOMER_SELECT: Final[str] = 'select[ng-model="custId"]'
    OPEN_ACCOUNT_CURRENCY_SELECT: Final[str] = 'select[ng-model="currency"]'
    OPEN_ACCOUNT_PROCESS_BTN_NAME: Final[str] = "Process"

    # Add Customer form inputs
    FNAME_INPUT: Final[str] = 'input[ng-model="fName"]'
    LNAME_INPUT: Final[str] = 'input[ng-model="lName"]'
    POSTCD_INPUT: Final[str] = 'input[ng-model="postCd"]'

    # Customer list table
    CUSTOMER_TABLE_ROWS: Final[str] = 'table.table tbody tr'
    SEARCH_CUSTOMER_INPUT: Final[str] = 'input[ng-model="searchCustomer"]'

    CUSTOMER_NAME_CELLS: Final[str] = 'table.table tbody tr td:first-child'
