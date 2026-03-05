import pytest

from pages.page_objects.banking_page import BankingPage

CUSTOMERS = [
    "Harry Potter",
    "Hermoine Granger",
    "Ron Weasly",
    "Albus Dumbledore",
    "Neville Longbottom",
]


@pytest.mark.parametrize("customer_name", CUSTOMERS)
def test_customer_login_shows_welcome_greeting(
    banking_page: BankingPage,
    customer_name: str,
) -> None:
    banking_page.navigate()
    banking_page.login_as_customer(customer_name)

    first_name = customer_name.split()[0]
    welcome_heading = banking_page.page.get_by_text(first_name, exact=False).first
    welcome_heading.wait_for()
    assert first_name in welcome_heading.inner_text(), (
        f"Expected greeting to contain '{first_name}' but got: "
        f"'{welcome_heading.inner_text()}'"
    )



def test_customer_logout_returns_to_home_screen(banking_page: BankingPage) -> None:
    banking_page.navigate()
    banking_page.login_as_customer("Harry Potter")
    banking_page.logout()

    banking_page.customer_login_btn.wait_for()
    banking_page.bank_manager_login_btn.wait_for()
    assert banking_page.customer_login_btn.is_visible(), (
        "Customer Login button not visible after logout"
    )
    assert banking_page.bank_manager_login_btn.is_visible(), (
        "Bank Manager Login button not visible after logout"
    )



@pytest.mark.xdist_group("hermoine")
@pytest.mark.parametrize("deposit_amount", [100, 500, 1000])
def test_deposit_increases_balance_by_exact_amount(
    banking_page: BankingPage,
    deposit_amount: int,
) -> None:
    banking_page.navigate()
    banking_page.login_as_customer("Hermoine Granger")
    banking_page.select_first_account()

    balance_before = banking_page.get_balance()
    message = banking_page.deposit(deposit_amount)

    assert "successful" in message.lower(), (
        f"Deposit did not report success. Message: '{message}'"
    )

    balance_after = banking_page.get_balance()
    assert balance_after == balance_before + deposit_amount, (
        f"Expected balance {balance_before + deposit_amount}, "
        f"got {balance_after} after depositing {deposit_amount}"
    )

    # Restore account state so the balance doesn't accumulate across runs
    banking_page.withdraw(deposit_amount)



def test_withdrawal_exceeding_balance_shows_failure_message(
    banking_page: BankingPage,
) -> None:
    banking_page.navigate()
    banking_page.login_as_customer("Ron Weasly")
    banking_page.select_first_account()

    banking_page.deposit(200)
    balance = banking_page.get_balance()

    over_limit = balance + 1
    message = banking_page.withdraw(over_limit)

    assert "failed" in message.lower(), (
        f"Expected a failure message when withdrawing {over_limit} "
        f"with balance {balance}, but got: '{message}'"
    )

    # Undo the setup deposit so the account balance doesn't grow across runs
    banking_page.withdraw(200)



@pytest.mark.xdist_group("bank_manager")
def test_bank_manager_add_customer_shows_confirmation_alert(
    bank_manager_page: BankingPage,
) -> None:
    alert_text = bank_manager_page.add_customer(
        first_name="Test",
        last_name="Automation",
        post_code="E1W1AB",
    )

    assert alert_text, "No confirmation alert was received after adding a customer"
    assert "successfully" in alert_text.lower(), (
        f"Alert did not confirm success. Alert text: '{alert_text}'"
    )



@pytest.mark.xdist_group("bank_manager")
def test_bank_manager_customer_search_filters_results(
    bank_manager_page: BankingPage,
) -> None:
    all_names = bank_manager_page.get_customer_names()
    assert len(all_names) > 0, "Customer list is unexpectedly empty"

    search_term = "Harry"
    filtered_names = bank_manager_page.search_customer(search_term)

    assert len(filtered_names) > 0, (
        f"Search for '{search_term}' returned no results"
    )
    assert len(filtered_names) < len(all_names), (
        "Search did not reduce the number of visible customers"
    )
    assert all(search_term.lower() in name.lower() for name in filtered_names), (
        f"Some filtered results do not contain '{search_term}': {filtered_names}"
    )
