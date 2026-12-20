from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":390,"height":844},device_scale_factor=2)
    errs=[]
    pg.on("pageerror",lambda e: errs.append("PAGEERROR: "+str(e)))
    pg.on("console",lambda m: errs.append("CONSOLE: "+m.text) if m.type=="error" else None)
    pg.goto("file:///home/user/zika-src/index.html")
    pg.wait_for_timeout(500)
    print("first active:", pg.locator(".view.active").get_attribute("id"))
    # open chat from profile 微信 icon
    pg.locator("#viewProfile button:has-text('微信')").click()
    pg.wait_for_timeout(400)
    print("chat shown:", pg.locator("#pageChat").evaluate("e=>e.classList.contains('show')"))
    pg.screenshot(path="/home/user/tmpcheck/chat_init.png")
    # send text + reply
    pg.fill("#chatInput","今天想你了")
    pg.press("#chatInput","Enter")
    pg.wait_for_timeout(1100)
    print("rows after send:", pg.locator("#chatBody .chat-row").count())
    pg.screenshot(path="/home/user/tmpcheck/chat_reply.png")
    # plus menu
    pg.click(".chat-plus"); pg.wait_for_timeout(250)
    print("menu shown:", pg.locator("#chatPlusMenu").evaluate("e=>e.classList.contains('show')"))
    pg.screenshot(path="/home/user/tmpcheck/chat_menu.png")
    # stickers
    pg.click("text=表情包"); pg.wait_for_timeout(250)
    pg.screenshot(path="/home/user/tmpcheck/chat_stickers.png")
    pg.click("#stickerPanel .sticker-btn >> nth=0"); pg.wait_for_timeout(200)
    # pat
    pg.click(".chat-plus"); pg.click("text=拍一拍"); pg.wait_for_timeout(750)
    # transfer
    pg.click(".chat-plus"); pg.click("text=转账"); pg.wait_for_timeout(250)
    pg.fill("#transferAmt","52"); pg.click("text=确认转账"); pg.wait_for_timeout(900)
    pg.screenshot(path="/home/user/tmpcheck/chat_transfer.png")
    # multi
    pg.click(".chat-plus"); pg.click("text=连发"); pg.wait_for_timeout(1800)
    print("rows after multi:", pg.locator("#chatBody .chat-row").count())
    # log
    pg.click(".chat-plus"); pg.click("text=记录"); pg.wait_for_timeout(250)
    print("ask title:", pg.locator("#askTitle").inner_text())
    pg.screenshot(path="/home/user/tmpcheck/chat_log.png")
    pg.locator("#overlayAsk .sheet-close").click()
    # questionnaire
    pg.click(".chat-plus"); pg.click("text=问卷"); pg.wait_for_timeout(300)
    print("q shown:", pg.locator("#pageQuestion").evaluate("e=>e.classList.contains('show')"), "tab:", pg.locator(".q-tab.on").inner_text())
    pg.screenshot(path="/home/user/tmpcheck/question_empty.png")
    pg.click(".q-fab"); pg.wait_for_timeout(200)
    pg.fill("#askQInput","今天有没有想我？"); pg.click("text=提交问题"); pg.wait_for_timeout(1200)
    print("q item count:", pg.locator("#qBody .q-item").count())
    pg.screenshot(path="/home/user/tmpcheck/question_answered.png")
    pg.click(".q-tab >> nth=1"); pg.wait_for_timeout(200)
    print("q ta empty:", pg.locator(".q-empty").count())
    pg.click(".q-back"); pg.wait_for_timeout(250)
    # settings
    pg.click("#chatName"); pg.wait_for_timeout(300)
    pg.screenshot(path="/home/user/tmpcheck/chat_settings.png")
    pg.fill("#chatSetName","沈星回")
    pg.click("#toggleHideSend"); pg.wait_for_timeout(150)
    print("hideSend class:", pg.locator("#pageChat").evaluate("e=>e.classList.contains('hide-send')"))
    pg.click("#overlayChatSettings .sheet-close"); pg.wait_for_timeout(200)
    print("chatName after:", pg.locator("#chatName").inner_text())
    # call
    pg.locator(".chat-head .chat-round >> nth=1").click(); pg.wait_for_timeout(500)
    print("call shown:", pg.locator("#pageCall").evaluate("e=>e.classList.contains('show')"), "status:", pg.locator("#callStatus").inner_text())
    pg.screenshot(path="/home/user/tmpcheck/chat_calling.png")
    pg.wait_for_timeout(1800)
    print("status active:", pg.locator("#callStatus").inner_text())
    pg.screenshot(path="/home/user/tmpcheck/chat_call_active.png")
    pg.click("text=最小化"); pg.wait_for_timeout(350)
    print("pill shown:", pg.locator("#callPill").evaluate("e=>e.classList.contains('show')"))
    pg.click("#callPill"); pg.wait_for_timeout(300)
    pg.click("text=挂断"); pg.wait_for_timeout(350)
    print("call closed:", not pg.locator("#pageCall").evaluate("e=>e.classList.contains('show')"), "sys:", pg.locator("#chatBody .c-sys").last.inner_text())
    # close chat
    pg.locator(".chat-head .chat-round >> nth=0").click(); pg.wait_for_timeout(250)
    print("chat closed:", not pg.locator("#pageChat").evaluate("e=>e.classList.contains('show')"))
    print("ERRORS:", len(errs)); [print(e[:400]) for e in errs[:10]]
    b.close()
