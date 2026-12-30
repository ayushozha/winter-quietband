from playwright.sync_api import expect

def run(p,narrow,snap,out):
    el=p.locator
    click=lambda q: el(q).click()
    def still(key):
        p.evaluate("window.scrollTo(0,0)")
        snap(key)
    expect(el('output')).to_have_text('10 Hz')
    still('step1')
    el('#freq').press('End')
    expect(el('output')).to_have_text('29 Hz')
    still('step2')
    el('#range').select_option('8 30')
    assert float(el('#pct').inner_text()[:-1])>90
    still('step3')
    with p.expect_download() as transfer:
        click('#download')
    assert transfer.value.suggested_filename=='quietband.json'
