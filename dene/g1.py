from ek import *
sunucu()
with sync_playwright() as p:
    b,pg=ac(p); pg.screenshot(path='/tmp/s1.png'); pg.click('.dev'); pg.wait_for_timeout(1200); pg.screenshot(path='/tmp/s2.png'); pg.click('.konus .buyuk'); pg.wait_for_timeout(600); pg.click('.konus .buyuk'); pg.wait_for_timeout(1500); pg.screenshot(path='/tmp/s3.png'); pg.evaluate("Ses.acik=false")
    pg.click('.panel .buyuk'); pg.wait_for_timeout(2500); pg.screenshot(path='/tmp/s4.png'); print(pg.hatalar[:10]); b.close()
