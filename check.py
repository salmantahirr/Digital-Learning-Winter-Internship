from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME'),args=['--disable-gpu'])
    page=b.new_page()
    for width in [375,960]:
        page.set_viewport_size(dict(width=width,height=780))
        page.goto(Path('index.html').resolve().as_uri())
        for path,score in [('BACB',4),('ABAA',0),('BACA',3)]:
            for i,key in enumerate(path):
                assert page.locator('#next').is_hidden()
                page.get_by_role('button',name=key+' ·').press('Enter')
                assert page.locator('#feedback').inner_text()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                if width==960 and path=='BACB' and i==0:
                    page.screenshot(path='lesson.png',full_page=True)
                page.keyboard.press('Enter')
            assert page.locator('h1').inner_text().startswith(str(score)+' / 4')
            page.locator('#next').click()
        print(width,'passed')
    b.close()
