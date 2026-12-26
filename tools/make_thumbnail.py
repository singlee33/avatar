"""썸네일 만들기: 게임 그림 코드(dev/index.html)로 1200 × 630 그림을 그려서 thumbnail.png로 저장해요
사용법: python3 tools/make_thumbnail.py   (Playwright와 크롬이 필요해요)"""
import base64
import os
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DRAW = """async () => {
  await document.fonts.load('80px Jua', '아바타 꾸미기 만든이 뚜지 옷 방 동물 가족 미용실 가게 집에서 살아요');
  const q = document.createElement('canvas'); q.width = 1200; q.height = 630; const c = q.getContext('2d');
  c.fillStyle = '#c5ebfb'; c.fillRect(0, 0, 1200, 630); motif(c, 'cloud', 560, 62, 34, '#fff'); motif(c, 'cloud', 1120, 90, 28, '#fff');
  c.fillStyle = '#b8e2a0'; for (let x = -20; x < 1260; x += 118) { c.beginPath(); c.arc(x, 330, 82, 0, TAU); c.fill(); } c.fillStyle = '#d3efb9'; c.fillRect(0, 330, 1200, 300); c.fillStyle = '#eed0a4'; c.fillRect(0, 474, 1200, 6); c.fillStyle = '#fdebca'; c.fillRect(0, 480, 1200, 150);
  at(c, 1090, 452, .84, k => HOUSES.salon(k));
  at(c, 770, 460, 1.18, k => homeHouse(k, Object.assign({}, EXT0, { roofS: 2, roofC: 7, roofP: 6, roofD: 3, wallC: 6, wallP: 4, wallD: 2, doorC: 1, doorM: 1, winS: 3, winF: 1, curt: 4 })));
  [['ftulip', 0, 540, 480], ['fsun', 0, 492, 462], ['frose', 1, 588, 492], ['fhyd', 1, 1010, 496], ['gwheel', 2, 958, 474], ['fcosmos', 0, 1160, 500]].forEach(p => at(c, p[2], p[3], 1.05, k => drawGarden(k, p[0], look({ t: p[0], d: p[1] }), 1)));
  at(c, 690, 612, 2.35, k => drawAvatar(k, { skin: 0, hair: 10, hairC: 4, pin: 1, outfit: { t: 'dress', d: 2 }, bag: { t: 'bag', d: 1 } }, { dir: 'down', pose: 'v', happy: 1, t: 0 }));
  at(c, 905, 612, 2.35, k => drawAvatar(k, { skin: 0, hair: 12, hairC: 1, pin: 6, outfit: { t: 'hanbok', d: 2 } }, { dir: 'down', pose: 'cheer', happy: 1, t: 0 }));
  at(c, 548, 612, 2, k => drawPet(k, 'cheese', { ribbon: { t: 'pribbon', d: 2 } }, { face: 1, happy: 1, t: 0 })); at(c, 1046, 612, 2, k => drawPet(k, 'corgi', { bell: { t: 'pbell', d: 0 } }, { face: -1, t: 0 })); at(c, 1142, 596, 1.8, k => drawPet(k, 'poodle', { cloth: { t: 'ptee', d: 1 } }, { face: -1, t: 1 }));
  const T = (s, x, y, z, fill, line) => { c.font = `${z}px Jua, sans-serif`; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.lineJoin = 'round'; if (line) { c.strokeStyle = line; c.lineWidth = z * .24; c.strokeText(s, x, y); } c.fillStyle = fill; c.fillText(s, x, y); };
  T('아바타', 46, 196, 146, '#fff', '#6b4655'); T('꾸미기', 46, 344, 146, '#fff', '#6b4655');
  R(c, 46, 384, 318, 66, 22, '#ffe08a', '#6b4655', 5); T('옷 · 집 · 동물 가족', 72, 430, 38, '#5a3a48'); T('만든이 뚜지', 52, 508, 34, '#5a3a48', '#fffaf2');
  return q.toDataURL('image/png'); }"""

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None)
    pg = b.new_page()
    pg.goto((ROOT / "dev/index.html").as_uri())
    (ROOT / "thumbnail.png").write_bytes(base64.b64decode(pg.evaluate(DRAW).split(",")[1]))
    b.close()
print("thumbnail.png (1200 × 630)")
