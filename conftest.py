from collections.abc import Generator
import tkinter as tk

import pytest
from playwright.sync_api import Browser, BrowserContext, BrowserType, Page

from pages.page_objects.banking_page import BankingPage


def _screen_size() -> tuple[int, int]:
    root = tk.Tk()
    root.withdraw()
    w, h = root.winfo_screenwidth(), root.winfo_screenheight()
    root.destroy()
    return w, h


@pytest.fixture()
def banking_page(
    browser_type: BrowserType,
    browser_type_launch_args: dict,
) -> Generator[BankingPage, None, None]:
    w, h = _screen_size()
    launch_args = {**browser_type_launch_args, "args": [f"--window-size={w},{h}"]}
    browser: Browser = browser_type.launch(**launch_args)
    context: BrowserContext = browser.new_context(viewport=None)
    page: Page = context.new_page()

    yield BankingPage(page)

    context.close()
    browser.close()


@pytest.fixture()
def bank_manager_page(banking_page: BankingPage) -> BankingPage:
    banking_page.navigate()
    banking_page.login_as_bank_manager()
    return banking_page
