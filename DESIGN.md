---
version: alpha
name: 정책셰프 (policychef)
description: 김현성(태하)의 프로필·평전 사이트 policychef.com의 디자인 기준. style.css의 실제 값에서 뽑았다(2026-12-08).
colors:
  paper: "#F5F8F7"
  paper-2: "#E9F0EE"
  ink: "#10302E"
  ink-soft: "#4E6563"
  rule: "#CFDCD9"
  teal: "#136B66"
  coral: "#D95B43"
  amber: "#D9962B"
  coral-text: "#B23F2A"
  amber-text: "#85580B"
  sky: "#2E6FA3"
  night: "#0B1413"
  night-2: "#13201E"
  cream: "#EEE8DA"
  paper-dark: "#0E1816"
  paper-2-dark: "#16231F"
  ink-dark: "#E4EEEC"
  ink-soft-dark: "#9DB3AF"
  rule-dark: "#2A3B38"
  teal-dark: "#5BBFB5"
  coral-dark: "#F07E66"
  amber-dark: "#EDB250"
  sky-dark: "#7DB3DD"
typography:
  display-hero:
    fontFamily: Noto Serif KR
    fontSize: 68px
    fontWeight: 800
    lineHeight: 1.18
    letterSpacing: -0.01em
  heading-section:
    fontFamily: Noto Serif KR
    fontSize: 28px
    fontWeight: 800
    lineHeight: 1.35
  quote:
    fontFamily: Noto Serif KR
    fontSize: 30px
    fontWeight: 600
    lineHeight: 1.5
  number:
    fontFamily: Noto Serif KR
    fontSize: 30px
    fontWeight: 800
    lineHeight: 1.2
  body:
    fontFamily: Noto Sans KR
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.75
  nav:
    fontFamily: Noto Sans KR
    fontSize: 15px
    fontWeight: 600
    letterSpacing: -0.01em
  label:
    fontFamily: Noto Sans KR
    fontSize: 12px
    fontWeight: 500
    letterSpacing: 0
rounded:
  sm: 8px
  md: 14px
  lg: 18px
  pill: 999px
spacing:
  xs: 4px
  sm: 8px
  md: 12px
  lg: 20px
  gutter: 20px
  container: 1120px
  container-wide: 1240px
  container-max: 1320px
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.pill}"
    padding: 10px 24px
  button-primary-hover:
    backgroundColor: "{colors.coral}"
    textColor: "#FFFFFF"
  nav-cta:
    backgroundColor: "{colors.cream}"
    textColor: "{colors.night}"
    rounded: "{rounded.pill}"
    padding: 8px 18px
  nav-cta-hover:
    backgroundColor: "{colors.coral}"
    textColor: "#FFFFFF"
  topnav:
    backgroundColor: "{colors.night}"
    textColor: "{colors.cream}"
  card:
    backgroundColor: "{colors.paper-2}"
    rounded: "{rounded.md}"
    padding: 22px 20px
  topic-card:
    backgroundColor: "{colors.paper-2}"
    rounded: "{rounded.lg}"
    padding: 24px 22px
---

## Overview

'보는 프로필'이다. 읽히기 전에 먼저 보이는 사이트라서 사진이 디자인을 이끈다. 첫 화면 하나에 생각 하나, 큰 글자와 좁은 자간, 절제한 움직임이 원칙이다. 색은 바탕·글자·회색에 포인트 하나(코랄)로 쓴다. 효과는 새로 더하지 않는다. 심플이 최선이다.

상세 규칙(PC·모바일 배치, 배포, 검수)은 Claude 스킬 policychef-site가 정한다. 이 파일은 그 스킬이 가리키는 값의 기준표다. 값이 바뀌면 style.css와 이 파일을 같이 고친다.

## Colors

- **paper · paper-2:** 바탕. 아주 옅은 청록빛 흰색과 그보다 한 단 짙은 면(카드).
- **ink · ink-soft:** 본문 글자와 보조 글자. 순검정이 아니라 짙은 청록.
- **teal:** 링크, 연도, 숫자, 카드 윗줄. 사이트의 기본 색.
- **coral:** 하나뿐인 포인트. 호버, 포커스 테두리, 강조 표시에만 쓴다. 넓은 면을 칠하지 않는다.
- **coral-text · amber-text:** 밝은 바탕 위 작은 글자(24px 미만)에는 coral·amber 대신 이 색을 쓴다(CSS 변수 --coral-t, --amber-t). 대비 4.5 이상을 지키려는 것이다.
- **amber · sky:** 보조 분류 색(레시피 표시, 지도·도식). 한 화면에 많이 섞지 않는다.
- **night · cream:** 상단 메뉴와 어두운 첫 화면. 메뉴 띠는 어디서나 같은 어두운 띠다.
- **-dark 토큰:** 다크 모드(`prefers-color-scheme: dark`, `data-theme="dark"`)에서 같은 이름의 값을 바꿔 쓴다.

## Typography

- 제목은 본명조 계열(Noto Serif KR), 본문은 본고딕 계열(Noto Sans KR), 라벨·연도도 본고딕(숫자는 tabular-nums). IBM Plex Mono는 2026-12-15에 뺐다: 라벨이 대부분 한글이라 고정폭 영문 글꼴이 한 줄 안에서 섞여 보였다. 글꼴을 새로 들이지 않는다.
- 제목 크기는 `clamp()`로 화면에 맞춘다. 표의 값은 큰 화면 기준 상한이다(히어로 36~68px, 섹션 제목 22~28px).
- 한글은 `word-break:keep-all`. 문단은 `text-wrap:pretty`, 제목은 `text-wrap:balance`.
- PC 본문 한 줄은 40em 안팎(한글 마흔 자 안팎)으로 잡는다. ch 단위는 한글 폭의 절반이라 쓰지 않는다.
- 숫자는 `font-variant-numeric:tabular-nums`.

## Layout

- 본문 폭은 `--W` 변수 하나로 관리한다: 1120px, 1400px 이상 1240px, 1700px 이상 1320px.
- 휴대폰이 먼저다. PC 규칙은 `min-width:1100px` 안에서만, 두 단 배치는 1280px 이상에서 쓴다.
- PC에서 글과 사진은 위아래로 쌓지 않고 옆에 둔다(왼쪽 글 묶음 sticky, 오른쪽 사진 흐름).
- 간격은 4·8·12·20px을 기본으로 쓰고, 섹션 위아래 여백은 `clamp(80px,10vw,136px)`처럼 화면에 맞춘다.
- 내비게이션은 한 줄. 드롭다운과 겹 메뉴를 쓰지 않는다.

## Elevation & Depth

그림자로 높이를 만들지 않는다. 면은 paper와 paper-2의 차이로 나누고, 상단 메뉴만 반투명 어두운 띠에 블러(14px)를 쓴다. 호버 때 카드가 2~3px 떠오르는 것이 높이 표현의 전부다.

## Shapes

- 카드·영상 틀·사진 묶음: 14px. 주제 카드: 18px. 건너뛰기 링크 등 작은 상자: 8px.
- 버튼과 메뉴 CTA는 알약(999px).
- 사진은 모서리를 크게 깎지 않는다. 사진의 윤곽이 먼저다.

## Components

- **button-primary(.btn-dark):** 짙은 글자색 바탕의 알약 버튼. 호버하면 코랄로 바뀐다.
- **btn-text:** 밑줄 한 줄짜리 글자 버튼. 호버하면 코랄.
- **nav-cta(강연 문의):** 크림색 알약. 호버하면 코랄.
- **card(.p-col, .bookcard):** paper-2 면, 14px 모서리, 테두리 없음.
- **topic-card(.t-card):** paper-2 면, 18px 모서리, 윗줄 4px teal. 호버 때 3px 떠오름.
- **사진 캡션:** 평전 기록이라 캡션을 단다. 끝에 출처 기관을 적는다.

## Do's and Don'ts

- Do: 본인이 나온 선명한 공식 사진을 앞자리에 둔다. 사진을 나란히 효율 있게 놓는다.
- Do: 조용한 호버만 쓴다(카드 2px 떠오름, 사진 1.02~1.03 확대). `prefers-reduced-motion`이면 모두 멈춘다.
- Do: 탭 영역은 44px 이상, 포커스는 코랄 2px 테두리.
- Don't: 셰이더·3D·시네마틱 효과, 자동 넘김 캐러셀, 스크롤 가로채기, 텍스트 패럴랙스.
- Don't: 코랄로 넓은 면을 칠하거나, 한 화면에 분류 색을 넷 이상 섞기.
- Don't: 카피에 '혁신적인·획기적인·차세대·원활한·강력한·여정·생태계·시너지', 엠대시, 본문 느낌표, 이모지 글머리표.
- Don't: 지어낸 수치·후기·인용, 남의 사진을 그의 사진처럼 쓰기.
- Don't: 제목 위 영문 고정폭·자간 넓힌 라벨, 가운뎃점으로 이은 메타 문자열('A · B · C'), 'WORD —' 꼴 라벨. 라벨이 필요하면 '서울, 2011~2017년 사진 기록'처럼 우리말 한 구절로 쓴다.
- Don't: 링크·버튼 글 끝의 장식 화살표(→, ↘). 바깥으로 나가는 링크 표시 ↗와, 내용이 '무엇에서 무엇으로'인 화살표만 둔다.
- Don't: 순서가 없는 섹션에 번호(01·02…) 달기. 번호는 연대기·단계처럼 진짜 차례가 있는 목록(길 네 자리, 물음의 계보, 명제 목록)에만 쓴다.
- Don't: 첫 화면 제목 안 강조를 둘 넘게 겹치기. 지금은 별표(각주 표시)와 끝의 코랄 점, 둘뿐이다.
- Don't: 홈에 같은 강도의 사진 벽을 여럿 쌓기. 홈의 사진 묶음은 한 곳에 9장 안팎, 나머지는 이야기 페이지 '사진으로 남은 현장'(story.html#photos)에 모은다.
- Don't: 카드마다 다른 윗줄 색. 분류 색(청록·코랄·주황·하늘)은 점선면 다섯 점처럼 색이 무엇을 뜻하는지 화면에 적혀 있을 때만 쓴다.
- Do: 사진 `sizes`는 실제로 그려지는 폭을 재서 적는다(휴대폰 vw, 태블릿·PC px). 큰 원본을 작은 칸에 내려받게 두지 않는다.
