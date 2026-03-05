import re

from playwright.sync_api import Dialog, Locator, Page, expect

import config
from pages.locators.banking_locators import BankingLocators


class BankingPage:
    def __init__(self, page: Page) -> None:
        self.page = page

        self.customer_login_btn: Locator = page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.CUSTOMER_LOGIN_BTN_NAME,
        )
        self.bank_manager_login_btn: Locator = page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.BANK_MANAGER_LOGIN_BTN_NAME,
        )
        self.logout_btn: Locator = page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.LOGOUT_BTN_NAME,
        )
        self.balance_span: Locator = page.locator(BankingLocators.BALANCE_SPAN)
        self.add_customer_tab: Locator = page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.ADD_CUSTOMER_BTN_NAME,
        )
        self.customers_tab: Locator = page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.CUSTOMERS_BTN_NAME,
        )
        self.home_btn: Locator = page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.HOME_BTN_NAME,
        )

    def navigate(self, url: str = config.BANKING_URL) -> None:
        self.page.goto(url)
        expect(self.customer_login_btn).to_be_visible(
            timeout=config.PAGE_LOAD_TIMEOUT
        )
        expect(self.bank_manager_login_btn).to_be_visible()

    def login_as_customer(self, customer_name: str) -> None:
        self.customer_login_btn.click()

        customer_select: Locator = self.page.locator(
            BankingLocators.CUSTOMER_SELECT
        )
        expect(customer_select).to_be_visible()
        self.page.locator(BankingLocators.CUSTOMER_OPTION).first.wait_for(
            state="attached", timeout=config.PAGE_LOAD_TIMEOUT
        )
        customer_select.select_option(label=customer_name)

        login_submit: Locator = self.page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.CUSTOMER_LOGIN_SUBMIT_NAME,
        )
        expect(login_submit).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)
        login_submit.click()

        account_select: Locator = self.page.locator(
            BankingLocators.ACCOUNT_SELECT
        )
        expect(account_select).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)

    def logout(self) -> None:
        self.logout_btn.click()
        expect(self.home_btn).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)
        self.home_btn.click()
        expect(self.customer_login_btn).to_be_visible(
            timeout=config.PAGE_LOAD_TIMEOUT
        )

    def select_first_account(self) -> None:
        account_select: Locator = self.page.locator(
            BankingLocators.ACCOUNT_SELECT
        )
        options = account_select.locator("option").all()
        for option in options:
            value = option.get_attribute("value")
            if value:
                account_select.select_option(value=value)
                break

    def get_balance(self) -> int:
        expect(self.balance_span).to_be_visible()
        text = self.balance_span.inner_text().strip()
        return int(text)

    def _open_transaction_tab(self, tab_name: str) -> None:
        tab_btn: Locator = self.page.get_by_role(
            BankingLocators.BUTTON_ROLE, name=tab_name
        )
        expect(tab_btn).to_be_visible()
        tab_btn.click()

    def deposit(self, amount: int) -> str:
        self._open_transaction_tab(BankingLocators.DEPOSIT_BTN_NAME)

        submit_btn: Locator = self.page.locator("button[type='submit']").filter(
            has_text=BankingLocators.DEPOSIT_SUBMIT_BTN_NAME
        )
        expect(submit_btn).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)

        amount_input: Locator = self.page.locator(BankingLocators.AMOUNT_INPUT)
        amount_input.fill(str(amount))
        submit_btn.click()

        msg_locator: Locator = self.page.locator(BankingLocators.TRANSACTION_MSG)
        expect(msg_locator).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)
        return msg_locator.inner_text().strip()

    def withdraw(self, amount: int) -> str:
        self._open_transaction_tab(BankingLocators.WITHDRAWL_BTN_NAME)

        # Use type="submit" to avoid matching the "Withdrawl" tab button
        submit_btn: Locator = self.page.locator("button[type='submit']").filter(
            has_text=BankingLocators.WITHDRAW_SUBMIT_BTN_NAME
        )
        expect(submit_btn).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)

        amount_input: Locator = self.page.locator(BankingLocators.AMOUNT_INPUT)
        amount_input.fill(str(amount))

        msg_locator: Locator = self.page.locator(BankingLocators.TRANSACTION_MSG)
        stale_text = msg_locator.inner_text().strip() if msg_locator.is_visible() else None

        submit_btn.click()

        if stale_text:
            expect(msg_locator).not_to_have_text(stale_text, timeout=config.PAGE_LOAD_TIMEOUT)
            expect(msg_locator).to_have_text(re.compile(r"\S"), timeout=config.PAGE_LOAD_TIMEOUT)
        else:
            expect(msg_locator).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)
        return msg_locator.inner_text().strip()

    def get_transaction_row_count(self) -> int:
        self._open_transaction_tab(BankingLocators.TRANSACTIONS_BTN_NAME)
        rows: Locator = self.page.locator(BankingLocators.TRANSACTION_ROWS)
        return rows.count()

    def login_as_bank_manager(self) -> None:
        self.bank_manager_login_btn.click()
        expect(self.add_customer_tab).to_be_visible(
            timeout=config.PAGE_LOAD_TIMEOUT
        )

    def open_account_for_customer(
        self, customer_name: str, currency: str = "Dollar"
    ) -> None:
        open_account_tab: Locator = self.page.get_by_role(
            BankingLocators.BUTTON_ROLE, name=BankingLocators.OPEN_ACCOUNT_BTN_NAME
        )
        open_account_tab.click()

        customer_select: Locator = self.page.locator(
            BankingLocators.OPEN_ACCOUNT_CUSTOMER_SELECT
        )
        expect(customer_select).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)
        customer_select.select_option(label=customer_name)

        currency_select: Locator = self.page.locator(
            BankingLocators.OPEN_ACCOUNT_CURRENCY_SELECT
        )
        currency_select.select_option(label=currency)

        def _handle_dialog(dialog: Dialog) -> None:
            dialog.accept()

        self.page.once("dialog", _handle_dialog)
        self.page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.OPEN_ACCOUNT_PROCESS_BTN_NAME,
        ).click()

    def add_customer(
        self, first_name: str, last_name: str, post_code: str
    ) -> str:
        self.add_customer_tab.click()

        self.page.locator(BankingLocators.FNAME_INPUT).fill(first_name)
        self.page.locator(BankingLocators.LNAME_INPUT).fill(last_name)
        self.page.locator(BankingLocators.POSTCD_INPUT).fill(post_code)

        add_btn: Locator = self.page.get_by_role(
            BankingLocators.BUTTON_ROLE,
            name=BankingLocators.ADD_CUSTOMER_BTN_NAME,
        ).last  # The submit button inside the form (second "Add Customer" button)

        captured: list[str] = []

        def _handle_dialog(dialog: Dialog) -> None:
            captured.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", _handle_dialog)
        add_btn.click()

        return captured[0] if captured else ""

    def get_customer_names(self) -> list[str]:
        self.customers_tab.click()

        search_input: Locator = self.page.locator(
            BankingLocators.SEARCH_CUSTOMER_INPUT
        )
        expect(search_input).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)

        name_cells: Locator = self.page.locator(
            BankingLocators.CUSTOMER_NAME_CELLS
        )
        return [cell.inner_text().strip() for cell in name_cells.all()]

    def search_customer(self, query: str) -> list[str]:
        self.customers_tab.click()

        search_input: Locator = self.page.locator(
            BankingLocators.SEARCH_CUSTOMER_INPUT
        )
        expect(search_input).to_be_visible(timeout=config.PAGE_LOAD_TIMEOUT)
        search_input.fill(query)

        name_cells: Locator = self.page.locator(
            BankingLocators.CUSTOMER_NAME_CELLS
        )
        return [cell.inner_text().strip() for cell in name_cells.all()]
