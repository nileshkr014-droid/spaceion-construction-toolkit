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
        assert tabs.count() == 16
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
        for index in range(16):
            tabs.nth(index).click()
            assert page.evaluate("document.documentElement.scrollWidth <= 375")
        tabs.nth(7).click()
        page.locator(".fields input").nth(1).fill("100")
        def set_fields(values):
            for n, value in enumerate(values):
                page.locator("#body .fields input").nth(n).fill(str(value))

        for index, expected in [(8,"₹10,000"),(9,"111.86 kg"),(10,"9"),
                                (11,"14"),(12,"51.21 kg")]:
            tabs.nth(index).click()
            value = page.inner_text(".big")
            print(index, value)
            assert value == expected
        tabs.nth(8).click()
        set_fields([100, 18])
        assert page.inner_text(".big") == "₹118"
        page.locator("[type=checkbox]").check()
        set_fields([118,18])
        assert "₹100" in page.inner_text("#result")

        tabs.nth(13).click()
        set_fields(["Test crew","B01","2026-10-10",5,100,200])
        page.click("#add")
        def line(values):
            for n, value in enumerate(values):
                page.locator("#body tbody input").nth(n).fill(str(value))
        line(["Labour","days",2,1000])
        assert "₹1,600" in page.inner_text(".grand")
        tabs.nth(14).click()
        page.click("#copy")
        set_fields(["Sample client","Q01","2026-10-10",975,18])
        assert "₹11,800" in page.inner_text(".grand")
        page.fill("textarea","Valid for 15 days")
        page.click("#lang")
        assert "कोटेशन" in page.inner_text("h1")
        assert "₹11,800" in page.inner_text(".grand")
        assert page.pdf().startswith(b"%PDF")
        tabs.nth(15).click()
        set_fields([1000])
        page.click("#add")
        line(["2026-10-10","Materials","Tiles",1200,500])
        assert "₹700" in page.inner_text("#total")
        assert "₹200" in page.inner_text(".grand")
        page.click("#lang")
        assert "Over budget" in page.inner_text(".grand")
        for index in range(8,16):
            tabs.nth(index).click()
            with page.expect_download() as download:
                page.click("#export")
            assert "Test project" in download.value.path().read_text(encoding="utf-8-sig")
        page.click("#lang")
        for index in range(16):
            tabs.nth(index).click()
            assert page.evaluate("document.documentElement.scrollWidth <= 375")
            assert page.locator("#report").text_content().startswith("◢ SPACEION")
        assert not errors, errors
        browser.close()
        print("All sixteen worksheets passed.")


if __name__ == "__main__":
    test_toolkit()
