# 만져 보는 쪽지 · 『소상공인을 버린 AI』 (policychef.vercel.app/book/)

- 구조: 프롤로그 + 1~12장 + 에필로그, 쪽지 175장. 장마다 `book/<장>/index.html`.
- 원본: `tools/book/src/<장>.html` (머리·아래 막대는 build.py가 감싼다). 고친 뒤 `python3 tools/book/build.py` → `book/`에 생성.
- 1장(`book/ch01/`)은 src 없이 직접 쓴 파일이다. 고칠 때 그 파일을 바로 고친다.
- 공통 부품: `book/assets/deck.css`·`deck.js` (가로 넘김, 세로 틈 진행 막대, 숫자 올리기 data-count, 막대 .bar i[data-w], 눌러 뒤집기 .tap, 단계 드러내기 data-step).
- 디자인: 책 표지의 먹색 + 민트 #2ED3A0, 전환 연두 #E4EE8E, 문제 레드 #E5483B. Noto Sans KR · Noto Serif KR · Yeon Sung.
- 원고 기준: 1부 20260109_1부, 2부 20260109_6~9장, 3부 통합원고 V3(10장)·교정 PDF(11·12장·에필로그), 프롤로그 V3. 인쇄본과 대조가 남았다.
- 원고와 다르게 둔 곳: 65세 이상 '1,000만 명, 다섯 명 중 한 명'(원고 18%·900만), 배민 수수료 조정은 '협상 테이블에 올랐다'로, EU AI법 최대 7%(원고 10~30%), 개인정보 과태료 3,000만 원 언급 생략(2장).
