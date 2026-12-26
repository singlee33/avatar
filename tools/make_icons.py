"""앱 아이콘 만들기: 게임 그림 코드(dev/index.html)로 그려서 레포 맨 위 PNG 4개를 만들어요
사용법: python3 tools/make_icons.py   (Playwright와 크롬이 필요해요)"""
import base64
import os
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAW = """([z, full, far]) => {
  const q = document.createElement('canvas'); q.width = q.height = z; const c = q.getContext('2d'); c.scale(z / 512, z / 512);
  if (!full) { c.beginPath(); c.roundRect(0, 0, 512, 512, 112); c.clip(); }
  for (let i = 0; i < 16; i++) { c.fillStyle = i % 2 ? '#ffd3e0' : '#ffc4d6'; c.beginPath(); c.moveTo(256, 300); c.arc(256, 300, 520, i * Math.PI / 8, (i + 1) * Math.PI / 8); c.fill(); }
  const s = far ? .82 : 1; E(c, 256, 262, far ? 168 : 196, far ? 168 : 196, '#fffaf0'); c.translate(256, 256); c.scale(s, s); c.translate(-256, -256);
  at(c, 256, 590, 4.35, k => drawAvatar(k, { skin: 0, hair: 2, hairC: 1, pin: 0, outfit: { t: 'dress', d: 0 } }, { dir: 'down', noShadow: 1, happy: 1 }));
  at(c, 96, 492, 2.5, k => drawPet(k, 'cheese', {}, { noShadow: 1, happy: 1, t: 0 })); at(c, 424, 492, 2.5, k => drawPet(k, 'corgi', {}, { noShadow: 1, t: 0, face: -1 }));
  return q.toDataURL('image/png'); }"""
# 이름, 크기, 꽉 찬 사각형인지(아이폰·마스커블), 가장자리를 비울지
JOBS = [("icon-512.png", 512, False, False), ("icon-192.png", 192, False, False), ("icon-180.png", 180, True, False), ("icon-maskable-512.png", 512, True, True)]

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None)
    pg = b.new_page()
    pg.goto((ROOT / "dev/index.html").as_uri())
    for name, size, full, far in JOBS:
        url = pg.evaluate(DRAW, [size, full, far])
        (ROOT / name).write_bytes(base64.b64decode(url.split(",")[1]))
        print(name)
    b.close()
