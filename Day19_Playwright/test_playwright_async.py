"""
Playwright introduction covering browser launch, page navigation, sync and async tests, and basic assertions. This file focuses on playwright async.
"""

# Pre-requisite for Asynchronous execution
# install  pytest-asyncio
# command:   pip install pytest-asyncio

from playwright.async_api import async_playwright,Page, expect
import pytest

# Test case covering the verifyPageUrl async scenario.
@pytest.mark.asyncio
async def test_verify_page_url_async():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  #  headed mode
        my_page = await browser.new_page()
        await my_page.goto("https://demowebshop.tricentis.com/")
        await expect(my_page).to_have_url("https://demowebshop.tricentis.com/")
        await browser.close()

