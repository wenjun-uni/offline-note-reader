"""Run a local Chromium check with Python 3.12 and Playwright."""
import os
from pathlib import Path
from playwright.sync_api import expect, sync_playwright


def check(page):
    errors = []
    page.on('pageerror', lambda exception: errors.append(str(exception)))
    page.set_default_timeout(10000)
    page.route('https://**/*', lambda route: route.abort())
    page.route('http://**/*', lambda route: route.abort())
    page.goto((Path(__file__).resolve().parents[1] / 'index.html').as_uri())
    search = page.locator('#q')
    count = page.locator('#count')
    total = count.inner_text()
    search.fill('no_such_synthetic_example_314159')
    expect(count).to_have_text('0 篇')
    expect(page.locator('#empty')).to_be_visible()
    search.clear()
    expect(count).to_have_text(total)
    expect(page.locator('#empty')).to_be_hidden()
    assert not errors, errors


if __name__ == '__main__':
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, executable_path=os.getenv('CHROMIUM_PATH') or None)
        try:
            check(browser.new_page(viewport={'width': 1280, 'height': 850}))
        finally:
            browser.close()
    print('Passed: Regenerate the reader and verify full-text filtering')
