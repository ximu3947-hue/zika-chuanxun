from playwright.sync_api import sync_playwright
PIC="/home/user/tmpcheck/test_pic.png"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--no-sandbox"])
    ctx=b.new_context(viewport={"width":390,"height":844},device_scale_factor=2)
    pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e: errs.append("PAGEERROR: "+str(e)))
    pg.on("console",lambda m: errs.append("CONSOLE: "+m.text) if m.type=="error" else None)
    pg.goto("file:///home/user/zika-src/index.html"); pg.wait_for_timeout(400)
    print("first:", pg.locator(".view.active").get_attribute("id"))
    pg.screenshot(path="/home/user/tmpcheck/v3_01_first.png")
    # all profile pbtn labels
    labels=pg.locator("#viewProfile .pbtn").all_inner_texts(); print("profile buttons:", labels)
    for lb in ["朋友圈","信箱","微信"]:
        pg.locator(f"#viewProfile .pbtn:has-text('{lb}')").first.click(); pg.wait_for_timeout(350)
        print("open",lb,":",pg.evaluate("Array.from(document.querySelectorAll('.full-page.show,.chat-page.show,.simple-modal.show')).map(e=>e.id)"))
        if lb=="朋友圈": pg.screenshot(path="/home/user/tmpcheck/v3_02_moments_open.png")
        for sel in [".chat-page.show .chat-head .chat-round", ".full-page.show .fp-back", ".simple-modal.show .simple-x"]:
            el=pg.locator(sel)
            if el.count() and el.first.is_visible(): el.first.click(); pg.wait_for_timeout(250); break
    # beautify
    pg.locator(".bottom-nav .nav-item[data-icon='beautify']").click(); pg.wait_for_timeout(350)
    print("beautify open:", pg.locator("#pageBeautify.show").count()==1)
    pg.screenshot(path="/home/user/tmpcheck/v3_03_beautify.png")
    # fill signature and bg image, icon replace
    pg.fill("#bfMyBio","你在左边"); pg.fill("#bfMomentsBio","记录生活的点滴"); pg.fill("#bfCss",".message-sent{background:#ffe3ef !important;color:#333 !important;}"); pg.wait_for_timeout(200)
    pg.click("#pageBeautify .bf-btn:has-text('应用 CSS')"); pg.wait_for_timeout(250)
    pg.screenshot(path="/home/user/tmpcheck/v3_03b_beautify_css.png")
    with pg.expect_file_chooser() as fc:
        pg.click("#pageBeautify .bf-row:has-text('主页壁纸') .bf-btn")
    fc.value.set_files(PIC); pg.wait_for_timeout(500)
    print("homeWall set:", "data:image" in (pg.evaluate("document.body.style.backgroundImage") or ""))
    pg.click("#pageBeautify .fp-back"); pg.wait_for_timeout(250)
    pg.screenshot(path="/home/user/tmpcheck/v3_04_home_wall.png")
    # icons each
    for lb in ["朋友圈","信箱"]:
        pg.locator(f"#viewProfile .pbtn:has-text('{lb}')").first.click(); pg.wait_for_timeout(400)
        opened=pg.evaluate("Array.from(document.querySelectorAll('.full-page.show,.chat-page.show,.simple-modal.show')).map(e=>e.id)")
        print(lb,"->",opened)
        if opened:
            pg.screenshot(path=f"/home/user/tmpcheck/v3_icon_{lb}.png")
            pg.locator(".full-page.show .fp-back").first.click(); pg.wait_for_timeout(250)
    # home page quick icons
    for lb in ["设置","字卡库"]:
        pg.locator(f".bottom-nav .nav-item:has-text('{lb}')").first.click(); pg.wait_for_timeout(300)
        print(lb,"overlay:",pg.locator(".overlay.show").count())
        pg.locator(".overlay.show .sheet-close, .overlay.show .close").first.click(); pg.wait_for_timeout(200)
    pg.evaluate("go('home')"); pg.wait_for_timeout(300)
    for lb in ["icity","陪伴","观影","小说"]:
        pg.locator(f"#viewHome .qbtn:has-text('{lb}')").first.click(); pg.wait_for_timeout(350)
        opened=pg.evaluate("Array.from(document.querySelectorAll('.full-page.show,.chat-page.show,.simple-modal.show')).map(e=>e.id)")
        print("home",lb,"->",opened)
        if opened:
            pg.screenshot(path=f"/home/user/tmpcheck/v3_home_{lb}.png")
            for sel in [".full-page.show .fp-back", ".simple-modal.show .simple-x"]:
                el=pg.locator(sel)
                if el.count() and el.first.is_visible(): el.first.click(); pg.wait_for_timeout(220); break
    for lb in ["商店","TA的手机"]:
        pg.locator(f"#viewHome .mini-btn:has-text('{lb}')").first.click(); pg.wait_for_timeout(350)
        opened=pg.evaluate("Array.from(document.querySelectorAll('.full-page.show,.full-page.show,.chat-page.show,.simple-modal.show')).map(e=>e.id)")
        print("home",lb,"->",opened)
        for sel in [".full-page.show .fp-back", ".simple-modal.show .simple-x"]:
            el=pg.locator(sel)
            if el.count() and el.first.is_visible(): el.first.click(); pg.wait_for_timeout(220); break
    pg.evaluate("go('profile')"); pg.wait_for_timeout(300)
    # mail interactions
    pg.locator("#viewProfile .pbtn:has-text('信箱')").first.click(); pg.wait_for_timeout(350)
    pg.screenshot(path="/home/user/tmpcheck/v3_mail_list.png")
    pg.locator("#mailList .letter-card").first.click(); pg.wait_for_timeout(250)
    print("letter reader:", pg.locator("#overlayAsk.show").count()==1)
    pg.screenshot(path="/home/user/tmpcheck/v3_mail_letter.png")
    pg.locator("#overlayAsk .btn:has-text('回复这封信')").click(); pg.wait_for_timeout(250)
    pg.fill("#letterBody","今天也很想你，记得早点休息。")
    pg.locator("#overlayAsk .btn:has-text('寄出这封信')").click(); pg.wait_for_timeout(300)
    pg.screenshot(path="/home/user/tmpcheck/v3_mail_sent.png")
    pg.wait_for_timeout(1500)
    print("letters now:", pg.evaluate("JSON.parse(localStorage.getItem('mirror_zika_chuanxun_v1')).letters.length"))
    pg.click("#pageMail .fp-back"); pg.wait_for_timeout(200)
    # diary
    pg.evaluate("openDiaryPage()"); pg.wait_for_timeout(350)
    pg.screenshot(path="/home/user/tmpcheck/v3_diary_feed.png")
    pg.click("#diaryTabPost"); pg.wait_for_timeout(200); pg.fill("#diaryPostInput","今天也有在好好生活。"); pg.click(".diary-send-btn"); pg.wait_for_timeout(350)
    print("diary first text:", pg.locator("#diaryFeed .diary-text").first.inner_text()[:20])
    pg.click("#diaryTabMine"); pg.wait_for_timeout(200); pg.screenshot(path="/home/user/tmpcheck/v3_diary_mine.png")
    pg.click("#pageDiary .fp-back"); pg.wait_for_timeout(200)
    # moments page
    pg.evaluate("openMomentsPage()"); pg.wait_for_timeout(350)
    pg.screenshot(path="/home/user/tmpcheck/v3_moments.png")
    pg.fill("#pmInput","今天的天很蓝"); pg.click(".moments-post button"); pg.wait_for_timeout(300)
    pg.locator("#momentsFeed input").first.fill("真好看"); pg.locator("#momentsFeed .minibtn:has-text('发送')").first.click(); pg.wait_for_timeout(300)
    print("moment cards:", pg.locator("#momentsFeed .moment-card").count())
    pg.click("#pageMoments .fp-back"); pg.wait_for_timeout(200)
    # shop
    pg.evaluate("openShopPage()"); pg.wait_for_timeout(350)
    pg.screenshot(path="/home/user/tmpcheck/v3_shop.png")
    pg.locator("#shopBody .minibtn:has-text('兑换')").first.click(); pg.wait_for_timeout(250)
    pg.click("#shopTabOrders"); pg.wait_for_timeout(200); print("orders:", pg.locator("#shopBody .shop-order").count())
    pg.click("#shopTabBuy"); pg.click("#pageShop .q-fab"); pg.wait_for_timeout(250); pg.fill("#wishInput","一场电影"); pg.locator("#overlayAsk .btn:has-text('加进心愿单')").click(); pg.wait_for_timeout(250)
    print("wishes:", pg.evaluate("JSON.parse(localStorage.getItem('mirror_zika_chuanxun_v1')).wishes"))
    pg.screenshot(path="/home/user/tmpcheck/v3_shop2.png")
    pg.click("#pageShop .fp-back"); pg.wait_for_timeout(150)
    # chat custom css
    pg.evaluate("openChat()"); pg.wait_for_timeout(350)
    pg.fill("#chatInput","你好"); pg.click(".chat-send"); pg.wait_for_timeout(600)
    pg.screenshot(path="/home/user/tmpcheck/v3_chat.png")
    print("ERRORS:", errs[:12])
    b.close()
