from playwright.sync_api import sync_playwright
PIC="/home/user/tmpcheck/test_pic.png"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--no-sandbox"])
    pg=b.new_context(viewport={"width":390,"height":844},device_scale_factor=2).new_page(); errs=[]
    pg.on("pageerror",lambda e: errs.append("PAGEERROR: "+str(e)))
    pg.on("console",lambda m: errs.append("CONSOLE: "+m.text) if m.type=="error" else None)
    pg.goto("file:///home/user/zika-src/index.html"); pg.wait_for_timeout(300)
    pg.locator(".bottom-nav .nav-item[data-icon='beautify']").click(); pg.wait_for_timeout(300)
    print("icons:", pg.locator("#bfIconGrid .bf-icon").count(), pg.locator("#bfIconGrid button").count())
    # scroll bottom
    pg.locator("#pageBeautify .fp-body").evaluate("el=>el.scrollTop=el.scrollHeight"); pg.wait_for_timeout(250)
    pg.screenshot(path="/home/user/tmpcheck/v3_bf_bottom.png")
    # icon replace emoji
    pg.locator("#bfIconGrid button").first.click(); pg.wait_for_timeout(250)
    print("icon edit open:", pg.locator("#overlayIconEdit.show").count())
    pg.fill("#iconEditEmoji","🌙"); pg.wait_for_timeout(150)
    pg.locator("#overlayIconEdit .btn:has-text('保存')").click(); pg.wait_for_timeout(300)
    print("icon override:", pg.evaluate("JSON.parse(localStorage.getItem('mirror_zika_chuanxun_v1')).settings.iconOverrides"))
    pg.screenshot(path="/home/user/tmpcheck/v3_bf_icons.png")
    # uploads for backgrounds
    for label in ["来电背景图","通话mini背景图","一起听邀请弹窗背景"]:
        with pg.expect_file_chooser() as fc:
            pg.locator(f"#pageBeautify .bf-row:has-text('{label}') .bf-btn").click()
        fc.value.set_files(PIC); pg.wait_for_timeout(350)
    print("callBg:", pg.evaluate("document.getElementById('pageCall').style.backgroundImage.slice(0,80)"))
    print("miniBg:", pg.evaluate("document.getElementById('callPill').style.backgroundImage.slice(0,80)"))
    # close beautify, test listen modal via music
    pg.locator("#pageBeautify .fp-back").click(); pg.wait_for_timeout(200)
    pg.evaluate("openSimple('music')"); pg.wait_for_timeout(300)
    pg.locator("#simpleActions .btn:has-text('一起听')").click(); pg.wait_for_timeout(300)
    print("listen open:", pg.locator("#overlayListen.show").count(), "bg:", pg.evaluate("document.getElementById('overlayListen').style.backgroundImage.slice(0,70)"))
    pg.screenshot(path="/home/user/tmpcheck/v3_listen.png")
    pg.locator("#overlayListen .btn:has-text('接受邀请')").click(); pg.wait_for_timeout(250)
    print("listen closed:", pg.locator("#overlayListen.show").count())
    # call page shows bg
    pg.locator("#simpleModal.show .simple-x").click(); pg.wait_for_timeout(200)
    pg.locator("#viewProfile .pbtn[data-icon='chat']").first.click(); pg.wait_for_timeout(250)
    pg.locator(".chat-head .chat-round:last-child").click(); pg.wait_for_timeout(500)
    print("call open:", pg.locator("#pageCall.show").count(), "callbg:", "data:image" in (pg.locator("#pageCall").get_attribute("style") or ""))
    pg.screenshot(path="/home/user/tmpcheck/v3_call.png")
    print("ERRORS:", errs[:10])
    b.close()
