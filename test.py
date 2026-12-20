from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
    errs=[]
    pg.on("pageerror",lambda e: errs.append("PAGEERROR: "+str(e)))
    pg.on("console",lambda m: errs.append("CONSOLE: "+m.text) if m.type=="error" else None)
    pg.goto("file:///home/user/zika-src/index.html")
    pg.wait_for_timeout(500)
    pg.screenshot(path="/home/user/tmpcheck/zika_home.png")
    # profile
    pg.evaluate("go('profile')"); pg.wait_for_timeout(300); pg.screenshot(path="/home/user/tmpcheck/zika_profile.png")
    # back home + open msg
    pg.evaluate("go('home')"); pg.evaluate("openMsg()"); pg.wait_for_timeout(350); pg.screenshot(path="/home/user/tmpcheck/zika_msg_empty.png")
    pg.fill("#msgInput","今天好累呀，想听你说说话")
    pg.click("text=送给TA，让TA用字卡回我")
    pg.wait_for_timeout(900)
    pg.screenshot(path="/home/user/tmpcheck/zika_msg_reply.png")
    # library
    pg.evaluate("closeOverlay('overlayMsg'); openLibrary()"); pg.wait_for_timeout(300); pg.screenshot(path="/home/user/tmpcheck/zika_library.png")
    # settings
    pg.evaluate("closeOverlay('overlayLibrary'); openSettings()"); pg.wait_for_timeout(300); pg.screenshot(path="/home/user/tmpcheck/zika_settings.png")
    print("ERRORS:", len(errs)); [print(e[:300]) for e in errs[:10]]
    # count list
    print("lib items:", pg.locator("#libList .lib-item").count(), "count text:", pg.locator("#libCount").inner_text())
    b.close()
