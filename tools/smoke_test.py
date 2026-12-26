"""빠른 검사: 개발용으로 이름 짓기 → 옷 사기 → 미션 → 동물 가족 → 동물 집 → 집 밖 꾸미기 → 공유를 해 보고 오류가 없는지 봐요.
정식 버전은 테스트 도구가 빠졌는지, 첫 화면이 뜨는지만 봐요.
사용법: python3 tools/smoke_test.py   (Playwright와 크롬이 필요해요: pip install playwright && playwright install chromium)"""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
bad = []


def check(name, ok, info=""):
    print(("좋아요  " if ok else "이상해요 ") + name, info)
    if not ok:
        bad.append(name)


with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None)
    errs = []
    pg = b.new_page(viewport={"width": 390, "height": 760})
    pg.on("pageerror", lambda e: errs.append(str(e)))
    ev = pg.evaluate
    pg.goto((ROOT / "dev/index.html").as_uri())
    ev("localStorage.clear()")
    pg.reload()
    pg.wait_for_timeout(500)
    pg.click("#btnNew")
    pg.fill("#avatarName", "검사")
    pg.click("text=다음")
    pg.click("text=마을로 출발")
    pg.click("text=알겠어요")
    check("처음 돈 50,000원", ev("G.money") == 50000)
    ev("(() => { G.eq.outfit = buy('dress', 0).id; })()")
    check("옷 사기", ev("G.money") == 49700)
    ev("(() => { G.ms.offers[0] = makeOffer('water'); startMission(0); while (G.ms.active) hitTarget(W.targets.find(t => !t.done)); })()")
    check("미션 하고 돈 받기", ev("G.money") == 50000)
    ev("(() => { G.hearts.cheese = 5; const s = { k: 'cheese', x: W.me.x, y: W.me.y, hold: 0, life: 9, t: 0 }; W.strays.push(s); adopt(s); pet('cheese').name = '치즈'; closeSheet(); })()")
    check("동물 가족", ev("G.pets.length") == 1)
    ev("(() => { G.houses.push({ sp: 'cat', roof: 0, name: '' }); buildGrid(); placePals(); putIn(pet('cheese'), 0); })()")
    check("동물 집에 넣기", ev("livingIn(0).length") == 1)
    ev("ui.outside('roof')")
    pg.click("text=성 지붕")
    pg.click(".stay")
    check("집 밖 꾸미기", ev("G.ext.roofS") == 3 and ev("G.money") == 49000)
    ev("ui.salon()")
    pg.click('.pic:has-text("숏컷")')
    pg.click(".stay")
    check("미용실", ev("G.av.hair") == 7)
    ev("ui.share()")
    pg.wait_for_timeout(300)
    check("공유 화면", pg.locator(".qrbox canvas").count() == 1 and pg.locator(".cardimg").count() == 1, pg.inner_text(".url"))
    r = b.new_page()
    r.on("pageerror", lambda e: errs.append("정식: " + str(e)))
    r.goto((ROOT / "index.html").as_uri())
    r.wait_for_timeout(500)
    check("정식 버전", r.evaluate("typeof devRows") == "undefined" and "개발용" not in r.content(), r.inner_text("#ver"))
    check("오류 없음", not errs, errs or "")
    b.close()
sys.exit(1 if bad else 0)
