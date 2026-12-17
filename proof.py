import os
from pathlib import Path
os.environ['PLAYWRIGHT_BROWSERS_PATH']=str(Path('.research/browser').resolve())
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    browser=p.firefox.launch(headless=True)
    page=browser.new_page(viewport={'width':1350,'height':960})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('console',lambda m:print(m.type,m.text[:140]) if m.type=='error' else None)
    page.goto(Path('EVA-Type/Title-Cards.html').resolve().as_uri())
    def wait(): page.wait_for_function('!document.querySelector("#save").disabled',timeout=6000)
    def download(path):
        wait()
        with page.expect_download() as dl: page.click('#save')
        dl.value.save_as(path)
        assert Image.open(path).size==(1440,1080)
    wait();page.screenshot(path='.research/editor.png',full_page=True);download('EVA-Type/TV-Print.png')
    page.click('#compare');download('.research/sharp.png');page.click('#compare');wait()
    page.select_option('#layout',index=1);page.select_option('#print',index=3);download('.research/end.png')
    page.select_option('#layout',index=2);download('.research/film.png')
    for i,row in enumerate(page.locator('.row').all()):
        row.click();wait(); assert page.locator('#face').evaluate('(el)=>el.selectedIndex')==i
        if i in (5,6,7):download(f'.research/type{i}.png')
    page.set_viewport_size({'width':390,'height':844});page.click('#reset');wait();page.screenshot(path='.research/phone.png',full_page=True)
    assert page.evaluate('document.body.scrollWidth')<=390
    assert not errors,errors
    browser.close()
    print('All nine embedded fonts, layouts, comparison and PNG export passed.')
