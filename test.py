"""Run with python test.py after installing Playwright and Chromium."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

EXPECTED = [
    "₹37,80,000", "₹10,975", "1,996", "7", "19",
    "₹3,23,500", "₹12,750", "17.77 L",
]


def test_toolkit():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.getenv("BROWSER_PATH"))
        page = browser.new_page()
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto(Path(__file__).with_name("index.html").resolve().as_uri())
        tabs = page.locator("nav button")
        assert tabs.count() == len(EXPECTED)
        for index, expected in enumerate(EXPECTED):
            tabs.nth(index).click()
            output = page.locator("#total" if index == 1 else ".big")
            assert output.inner_text() == ("Total " if index == 1 else "") + expected
            if index == 1:
                page.click("#add")
                inputs = page.locator("tbody tr:last-child input")
                inputs.first.fill("Test")
                inputs.last.fill("100")
                assert "₹11,075" in output.inner_text()
                page.locator("tbody tr:last-child button").click()
                assert expected in output.inner_text()
            with page.expect_download() as download:
                page.click("#export")
            report = download.value.path().read_text(encoding="utf-8-sig")
            assert "Spaceion Design" in report
            assert expected in report or (index == 1 and "10975" in report)
        page.locator(".fields input").nth(1).fill("1400")
        assert "exceed" in page.inner_text("#result")
        page.fill("#project", "Test project")
        page.reload()
        assert page.input_value("#project") == "Test project"
        page.set_viewport_size({"width": 375, "height": 812})
        for index in range(len(EXPECTED)):
            tabs.nth(index).click()
            assert page.evaluate("document.documentElement.scrollWidth <= 375")
        assert not errors, errors
        browser.close()
        print("All eight worksheets passed.")


if __name__ == "__main__":
    test_toolkit()
