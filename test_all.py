from playwright.sync_api import sync_playwright
PIC="/home/user/tmpcheck/test_pic.png"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/local/bin/chromium",args=["--no-sandbox"])
    ctx=b.new_context(viewport={"width":390,"height":844},device_scale_factor=2)
    pg=ctx.new_page()
    errs=[]
    pg.on("pageerror",lambda e: errs.append("PAGEERROR: "+str(e)))
    pg.on("console",lambda m: errs.append("CONSOLE: "+m.text) if m.type=="error" else None)
    pg.goto("file:///home/user/zika-src/index.html")
    pg.wait_for_timeout(400)
    print("first:", pg.locator(".view.active").get_attribute("id"))
    def close_simple():
        if pg.locator("#simpleModal.show").count(): pg.click("#simpleModal .simple-x"); pg.wait_for_timeout(120)
    def open_pbtn(label):
        pg.locator(f"#viewProfile .pbtn:has-text('{label}')").click(); pg.wait_for_timeout(220)
    # ---- profile all entries ----
    # image custom via direct clicks
    for sel in ["#profileCover","#profileAvatar","#polaroidImg"]:
        # polaroid img is child but parent handles click; click parent
        target = "#polaroidImg" if sel=="#polaroidImg" else sel
        with pg.expect_file_chooser() as fc:
            pg.click(target)
        fc.value.set_files(PIC); pg.wait_for_timeout(250)
    print("profile bg set:", "data:image" in (pg.locator("#profileCover").get_attribute("style") or ""),
          "avatar set:", pg.locator("#profileAvatar img").count(),
          "polaroid set:", "data:image" in (pg.locator("#polaroidImg").get_attribute("style") or ""))
    # chat via 微信 then close
    open_pbtn("微信"); print("chat open:", pg.locator("#pageChat.show").count()==1); pg.click(".chat-head .chat-round >> nth=0"); pg.wait_for_timeout(200)
    # moments
    open_pbtn("朋友圈"); print("moments modal:", pg.locator("#simpleModal.show").count()==1)
    pg.click("button:has-text('♡ 12')"); pg.wait_for_timeout(150)
    pg.fill("#mc_b1","今天也很喜欢你"); pg.click("#simpleActions button:has-text('评论')"); pg.wait_for_timeout(150)
    pg.fill("#momentInput","只给TA看的动态"); pg.click("text=发布朋友圈"); pg.wait_for_timeout(150)
    print("moment liked/custom:", "♥ 13" in pg.locator("#simpleActions").inner_text(), "只给TA看的动态" in pg.locator("#simpleActions").inner_text())
    pg.screenshot(path="/home/user/tmpcheck/app_moments.png"); close_simple()
    # 信箱
    open_pbtn("信箱"); print("mailbox open:", pg.locator("#overlayMsg.show").count()==1); pg.click("#overlayMsg .sheet-close"); pg.wait_for_timeout(150)
    # 网易云
    open_pbtn("网易云"); pg.click("#simpleActions button:has-text('播放') >> nth=0"); pg.wait_for_timeout(250)
    print("music playing:", "播放中" in pg.locator("#simpleActions").inner_text())
    pg.screenshot(path="/home/user/tmpcheck/app_music.png"); pg.click("#simpleActions button:has-text('停止播放')"); pg.wait_for_timeout(150); close_simple()
    # bottom tabs settings/beautify/library
    for label,ov in [("设置","#overlaySettings"),("美化","#overlayBeautify"),("字卡库","#overlayLibrary")]:
        pg.locator(f".nav-item:has-text('{label}')").click(); pg.wait_for_timeout(200)
        print(label,"open:", pg.locator(ov+".show").count()==1)
        pg.click(ov+" .sheet-close"); pg.wait_for_timeout(150)
    # settings clear images test after re-upload? skip clear now, test button exists
    pg.locator(".nav-item:has-text('设置')").click(); pg.wait_for_timeout(150)
    pg.click("text=清除自定义图片"); pg.wait_for_timeout(200)
    print("cleared profile cover:", pg.locator("#profileCover").get_attribute("style") in ("",None))
    pg.click("#overlaySettings .sheet-close"); pg.wait_for_timeout(150)
    # ---- home (dot click) ----
    pg.locator("#viewProfile .dot >> nth=1").click(); pg.wait_for_timeout(250)
    print("home active:", pg.locator(".view.active").get_attribute("id"))
    # home images custom
    for sel in ["#homeCover","#homeAvatarMe","#homeAvatarTa"]:
        with pg.expect_file_chooser() as fc:
            pg.click(sel)
        fc.value.set_files(PIC); pg.wait_for_timeout(220)
    print("home imgs:", "data:image" in (pg.locator("#homeCover").get_attribute("style") or ""), pg.locator("#homeAvatarMe img").count(), pg.locator("#homeAvatarTa img").count())
    pg.screenshot(path="/home/user/tmpcheck/home_custom.png")
    # bubble
    pg.locator("#viewHome .bubble >> nth=0").click(); pg.wait_for_timeout(200); print("bubble->msg:", pg.locator("#overlayMsg.show").count()==1); pg.click("#overlayMsg .sheet-close"); pg.wait_for_timeout(150)
    # quick apps
    for label,test in [("icity",None),("陪伴",None),("观影",None),("小说",None),("商店",None),("TA的手机",None),("纪念日",None)]:
        pg.locator(f"#viewHome button:has-text('{label}')").first.click(); pg.wait_for_timeout(220)
        ok=pg.locator("#simpleModal.show").count()==1
        print(label,"open:",ok,"| title:",pg.locator("#simpleTitle").inner_text())
        if label=="icity":
            pg.fill("#diaryInput","今天也很努力"); pg.click("text=存进日记本"); pg.wait_for_timeout(180); print(" diary saved:", "今天也很努力" in pg.locator("#simpleActions").inner_text())
        elif label=="陪伴":
            pg.click("#simpleActions button:has-text('抱抱')"); pg.wait_for_timeout(180); print(" company reply:", len(pg.locator("#simpleActions").inner_text())>10)
        elif label=="观影":
            pg.click("#simpleActions button:has-text('想看') >> nth=0"); pg.wait_for_timeout(150); pg.click("text=今晚随机选一部"); pg.wait_for_timeout(150); print(" movie pick:", "今晚就一起看" in pg.locator("#simpleActions").inner_text())
        elif label=="小说":
            pg.click("#simpleActions button >> nth=0"); pg.wait_for_timeout(180); print(" story text:", "返回书架" in pg.locator("#simpleActions").inner_text()); pg.click(".simple-back"); pg.wait_for_timeout(120)
        elif label=="商店":
            pg.click("#simpleActions button:has-text('兑换') >> nth=0"); pg.wait_for_timeout(180); print(" bought:", "×1" in pg.locator("#simpleActions").inner_text())
        elif label=="TA的手机":
            for app in ["相册","备忘录","通话","小秘密"]:
                pg.click(f"#simpleActions .simple-choice:has-text('{app}')"); pg.wait_for_timeout(150)
                print("  phone app", app, "->", pg.locator("#simpleTitle").inner_text(), "| back:", pg.locator(".simple-back").count())
                if app=="备忘录":
                    pg.fill("#phoneNote","想你了"); pg.click("text=保存备忘录"); pg.wait_for_timeout(140)
                pg.click(".simple-back"); pg.wait_for_timeout(140)
            pg.screenshot(path="/home/user/tmpcheck/app_phone.png")
        elif label=="纪念日":
            print(" anniv text:", pg.locator("#simpleText").inner_text()[:20])
        pg.screenshot(path=f"/home/user/tmpcheck/app_{label}.png")
        # some apps have back inside novel only; close via top close
        close_simple()
    # latest card
    pg.locator("#latestCard").click(); pg.wait_for_timeout(200); print("latest->msg:", pg.locator("#overlayMsg.show").count()==1); pg.click("#overlayMsg .sheet-close")
    # chat menus fully
    pg.locator("#viewHome .dot >> nth=0").click(); pg.wait_for_timeout(200)
    open_pbtn("微信"); pg.wait_for_timeout(200)
    # image send in chat via plus menu
    pg.click(".chat-plus")
    with pg.expect_file_chooser() as fc:
        pg.click(".plus-item:has-text('图片')")
    fc.value.set_files(PIC); pg.wait_for_timeout(300)
    print("chat image sent:", pg.locator("#chatBody .c-bubble.image img").count()>=1)
    # settings toggles
    pg.click("#chatName"); pg.wait_for_timeout(200)
    before=pg.locator("#pageChat").evaluate("e=>e.classList.contains('no-blur')")
    pg.click("#toggleChatBlur"); pg.wait_for_timeout(100)
    after=pg.locator("#pageChat").evaluate("e=>e.classList.contains('no-blur')")
    print("blur toggle changes:", before!=after)
    pg.click("#toggleChatBlur"); pg.click("#overlayChatSettings .sheet-close"); pg.wait_for_timeout(150)
    # chat plus each
    pg.click(".chat-plus"); pg.click(".plus-item:has-text('表情包')"); pg.wait_for_timeout(150); pg.click("#stickerPanel .sticker-btn >> nth=1"); pg.wait_for_timeout(150)
    pg.click(".chat-plus"); pg.click(".plus-item:has-text('拍一拍')"); pg.wait_for_timeout(700)
    pg.click(".chat-plus"); pg.click(".plus-item:has-text('连发')"); pg.wait_for_timeout(1700)
    pg.click(".chat-plus"); pg.click(".plus-item:has-text('转账')"); pg.wait_for_timeout(150); pg.fill("#transferAmt","66"); pg.click("text=确认转账"); pg.wait_for_timeout(750)
    pg.click(".chat-plus"); pg.click(".plus-item:has-text('记录')"); pg.wait_for_timeout(180); print("log:", pg.locator("#askTitle").inner_text()); pg.locator("#overlayAsk .sheet-close").click(); pg.wait_for_timeout(140)
    pg.click(".chat-plus"); pg.click(".plus-item:has-text('问卷')"); pg.wait_for_timeout(200); pg.click(".q-fab"); pg.fill("#askQInput","今天想我了吗"); pg.click("text=提交问题"); pg.wait_for_timeout(1100); print("question answered:", "已收到回答" in pg.locator("#qBody").inner_text()); pg.click(".q-back"); pg.wait_for_timeout(150)
    pg.screenshot(path="/home/user/tmpcheck/chat_final.png")
    print("ERRORS:", len(errs)); [print(e[:300]) for e in errs[:8]]
    b.close()
