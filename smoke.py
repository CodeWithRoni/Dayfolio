from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('CHROME'))
    for width in [375,1280]:
        tab=browser.new_page(viewport={'width':width,'height':850})
        tab.goto(Path('index.html').resolve().as_uri())
        def click(s): tab.get_by_text(s,exact=True).click(timeout=3000)
        click('বাংলা')
        assert 'ঢাকার' in tab.inner_text('main')
        click('EN')
        click('Wallet')
        click('10 🪙')
        click('For you')
        tab.locator('article button').last.click()
        tab.on('dialog',lambda d:d.accept())
        click('Unlock · 0.50 🪙')
        click('Save')
        tab.reload()
        click('Saved')
        click('Read →')
        assert 'Earnings reports' in tab.inner_text('main')
        assert '9.50' in tab.inner_text('#cash')
        click('Editor')
        for field in tab.locator('form input:not([type=number]),textarea').all():
            field.fill('Sample')
        click('Publish locally')
        assert tab.inner_text('h1')=='Sample'
        assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        tab.close()
    browser.close()
