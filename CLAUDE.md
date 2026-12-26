# 아바타 꾸미기 개발 메모

이어서 개발하는 사람(그리고 Claude)이 먼저 읽는 파일이에요.

## 주소

- 게임: https://avatar.ahza.app (깃헙 페이지 + 내 도메인, `CNAME`)
- 레포: https://github.com/singlee33/avatar
- 허브: https://singlee.ahza.app (레포에 토픽 `ttuji-hub`를 달면 나와요)
- 처음 적은 기획 메모 사진은 `docs/plan-note-1.jpg`에 있어요.

## 누가, 어떻게

- 기획자는 초등학교 3학년 **뚜지**고, 보호자가 같이 개발해요.
- 설명은 **한국어로, 초등학생이 이해할 수 있게** 쉽게 해요. 어려운 말은 풀어서 써요.
- 게임 화면과 문서에는 만든 사람을 **"만든이 뚜지"** 하나만 표시해요.
- 기획자가 정한 규칙은 아래 "꼭 지킬 규칙"에 적고, 바꾸기 전에 꼭 물어봐요.

## 꼭 지킬 규칙 (기획자가 정한 것)

- 게임 제목은 **아바타 꾸미기**예요. **혼자 하는 게임**이고, 아바타는 여자아이예요.
- 처음 시작할 때 **아바타 이름**을 정해요. 처음 돈은 **50,000원**이에요.
- 내 집 양쪽에 **소품 가게와 옷 가게**가 있어요. **상점은 둘과 다른 건물**이고, 작업실도 있어요. 연못이 있던 자리에는 **미용실**이 있어요.
- 소품 값: 가방 100, 지갑 200, 옷장 300, 화장대 400, 화장품 500, 금고 600, 침대 700, 베개 800, 이불 900원. 소품마다 디자인이 많아요.
- 옷 값: 원피스 300, 코트 600, 한복 900, 츄리닝 1,200, 재킷 1,500원.
- 돈은 **간단한 랜덤 미션**으로 벌어요. 하루 미션이 아니고, **용돈은 없어요.**
- 필요 없는 물건은 상점에 팔아요. **리폼한 물건도 원래 가격보다 싸게** 팔려요.
- **한 번 산 것은 여러 번 무료로** 써요. (먹어 없어지는 간식과 새로 짓는 동물 집은 빼고)
- 유기묘와 유기견은 **길에서도 자유롭게** 나타나요. **고양이 5종, 강아지 6종**이에요.
- 유기묘는 통조림과 츄르, 유기견은 개껌으로 길들여요. **간식은 값과 채워지는 마음이 모두 같아요.**
- 산책은 **한 마리 또는 두 마리**와 해요. 동물 옷과 소품은 상점에서 팔아요.
- 동물 집은 **한 채에 최대 3마리**이고, 동물을 집에 **넣고 나오게** 할 수 있어요.
- 염색은 **9가지 색**이에요.
- **집 외부도 꾸며요**: 지붕, 벽, 창문, 문, 울타리, 우체통, 정원 소품. 꽃 5종류(튤립, 코스모스, 해바라기, 장미, 수국)가 있어요.
- 맵은 크게, 게임은 **밝고 귀엽고 아기자기하게** 해요. 그림은 모두 직접 그려요. 다른 만화나 게임 캐릭터는 넣지 않아요.
- 설정에 **전체 화면**이 있어요. 처음 화면과 설정에 **친구에게 공유**가 있어요.
- 위에 고정된 그림이 **아래 메뉴를 가리면 안 돼요.** 넓은 화면에서는 그림을 왼쪽, 메뉴를 오른쪽에 둬요(`split`).

## 작업 순서

1. **개발용(`dev/index.html`)을 먼저 고쳐요.** 버전 표시는 `const VERSION='261227.01 개발용';`처럼 뒤에 "개발용"을 붙여요.
   - 정식 버전에서 뺄 부분은 이렇게 감싸요. HTML: `<!--DEV--> ... <!--/DEV-->`, CSS·JS: `/*DEV*/ ... /*/DEV*/`
   - 테스트 도구는 설정 맨 아래에 있어요(`devRows`). 개발용은 저장을 따로 해요(`avatar-dev-v1`).
   - 개발용은 `dev/` 폴더에 있어서 파일을 `../jua.woff2`처럼 `../`로 읽어요. 정식 버전을 만들 때 `../`를 떼요.
2. 기획자가 해 보고 "정식 버전 만들어줘"라고 하면: `python3 tools/build_release.py <버전>`
   - 개발용 부분을 빼고 `index.html`을 만들고, `sw.js`, `summary.md`, `README.md`, `plan.html`의 버전과 날짜도 바꿔요.
3. 빠른 검사: `python3 tools/smoke_test.py`
4. **게임이 바뀌면 기획서(`plan.html`)와 `summary.md`도 같이 고쳐요.** 그림이 바뀌면 `tools/make_thumbnail.py`도 다시 실행해요.
5. 바뀐 파일을 깃헙에 올려요. `summary.md`, 아이콘, 썸네일, `docs/`가 바뀌면 허브에 알아서 알려요.

## 버전 붙이는 법

정식 버전 기준으로 `날짜 6자리.그날 순번 2자리`를 써요. 예: `261226.01`. 다음 날 첫 버전은 `.01`부터 다시 시작해요.

## 코드 지도 (`dev/index.html` 하나에 다 있어요)

| 부분 | 찾을 말 |
|---|---|
| 게임 데이터 (물건, 디자인, 가격, 동물, 미션) | `const PROPS`, `CLOTHES`, `GOODS`, `GARDEN`, `EXT`, `SALON`, `KINDS`, `MISSIONS` |
| 작은 그림 도장 (하트, 곰돌이 등) | `const MO`, `motif` |
| 무늬 | `function pattern` |
| 아바타, 옷, 머리 | `drawAvatar`, `garment`, `hairBack`, `hairFront`, `hairPin` |
| 가구 / 동물 / 정원 소품 | `const FURN` / `drawPet`, `petCloth` / `drawGarden` |
| 건물 / 내 집 겉모습 / 창문 | `const HOUSES` / `homeHouse` / `houseWindow` |
| 저장, 예전 저장 맞추기 | `SAVE_KEY`, `fresh`, `normalize` |
| 돈, 사기, 팔기 | `earn`, `spend`, `buy`, `sell`, `sellPrice` |
| 마을 지도와 길 찾기 | `BLD`, `PLACES`, `ROADS`, `BLOCKS`, `findPath`, `drawWorld` |
| 길에 나타나는 동물 | `spawnStray`, `wander` |
| 동물 집에 넣기 | `putIn`, `takeOut`, `housePeek`, `houseInside` |
| 방 꾸미기 | `enterHome`, `drawHome`, `placeInRoom` |
| 미션과 미니 게임 | `makeOffer`, `setupMission`, `const games` |
| 창(가게, 미용실, 집 밖, 설정 등) | `const ui`, `openSheet`, `split` |
| 공유 (QR코드, 자랑 카드) | `SHARE_URL`, `makeQR`, `makeCard`, `ui.share` |
| 전체 화면, 앱 설치 | `setFull`, `installApp`, `screenRows` |
| 매 프레임 | `function frame` |

- 저장하는 값을 새로 만들면 `fresh`에 처음 값을 넣고, 꼭 `normalize`에서 예전 저장도 열리게 해요.
- 물건은 이름표가 아니라 **순서 번호**로 저장해요. 디자인을 더할 때는 목록 **맨 뒤에** 넣어요. 중간에 끼우면 예전 물건이 바뀌어요.

## 허브 약속 (허브가 이 파일들을 읽어요)

| 파일 | 약속 |
|---|---|
| `summary.md` | 맨 위 칸: `title, version, author, created, updated, description, type, status, url, repo, thumbnail, icon, play, plan, sketches, genre, platforms, orientation, language, tags` |
| `icon-512.png` | 512 × 512 앱 아이콘 |
| `thumbnail.png` | 1200 × 630 |
| `docs/` | 기획 그림 사진. `summary.md`의 `sketches`에 적어요 |

- 완성되면 `summary.md`를 `status: 완성`으로 바꿔요.

## 안전 규칙

- 실명, 학교, 사는 곳, 얼굴 사진은 화면과 파일 어디에도 넣지 않아요. 아바타 이름은 별명으로 짓게 안내해요.
- 개인 정보를 모으거나 서버로 보내지 않아요. 기록은 이 기기의 `localStorage`에만 저장해요.
- 자랑 카드도 이 기기에서만 만들어요. 공유 버튼을 눌러야 친구에게 가요.
- `localStorage` 키와 캐시 이름은 `avatar-`로 시작해요.
- 광고, 결제, 추적 코드는 넣지 않아요. 게임 속 돈은 진짜 돈이 아니에요.
- 동물은 아프거나 죽지 않아요.

## 기술 기본

- HTML 파일 하나에 그림(Canvas), 소리(Web Audio), 코드가 모두 있어요. 글꼴 `jua.woff2`만 따로 있어요.
- 휴대폰이 먼저예요. 터치와 키보드를 모두 지원하고, 가로·세로 화면에서 다 돼요.
- 건물과 나무는 미리 그려 두고(`sprite`), 화면 밖은 그리지 않아요(`onView`).
- 새 파일을 추가하면 `sw.js`의 `FILES`에도 넣어요.

## 파일

| 파일 | 내용 |
|---|---|
| `dev/index.html` | **원본.** 개발용 (테스트 도구 포함) |
| `index.html` | 정식 버전. 직접 고치지 말고 `build_release.py`로 만들어요 |
| `plan.html` | 기획서 |
| `summary.md` | 허브용 요약 |
| `manifest.webmanifest`, `sw.js` | 앱 설치, 오프라인 |
| `icon-*.png`, `thumbnail.png` | `tools/make_icons.py`, `tools/make_thumbnail.py`가 게임 그림 코드로 그려요 |
| `docs/` | 기획 메모 사진, 글꼴 라이선스 |
| `CNAME` | `avatar.ahza.app` |
| `.github/workflows/notify-hub.yml` | 허브에 알리기 (`HUB_TOKEN` 비밀값이 있으면 바로, 없어도 1시간 안에) |
