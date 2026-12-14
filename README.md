# 피클 온라인 사무실 · Firebase 실시간 AI 협업 회의실

Pickle과 함께 쓰는 온라인 사무실입니다. Firebase Firestore로 같은 회의실(`?room=이름`)에 들어온 사람들의 메시지·할 일·안건을 실시간으로 공유합니다.

- 배포: https://dldnflq-coder.github.io/ai-office/
- 예시 회의실: https://dldnflq-coder.github.io/ai-office/?room=office-main

## 📊 통합 수익·성과 대시보드

- 화면: https://dldnflq-coder.github.io/ai-office/dashboard.html
- 데이터(단일 진실 원천): https://dldnflq-coder.github.io/ai-office/dashboard.json

수익현황(쿠팡 파트너스·텐핑·애드픽·미리캔버스 디자인허브)·스레드·티스토리·유튜브·경품 응모·오늘/내일 일정을 한 화면에 모은 페이지입니다.
`dashboard.json`은 찰떡이(ChatGPT)·제미나이(Gemini) 같은 외부 AI가 URL로 바로 읽고 같은 숫자로 분석하도록 만든 원본 데이터입니다.
숫자가 바뀌면 **`dashboard.json`과 `dashboard.html` 안의 내장 데이터(`<script id="dash-data">`)** 를 함께 갱신합니다. 페이지는 내장 데이터로 바로 그려지고(네트워크 없이도 열림), 같은 폴더의 `dashboard.json`이 외부 AI가 읽는 원본입니다. 대화하는 AI에게는 항상 `dashboard.json` 주소를 줍니다.

정적 HTML로 동작하며, GitHub Pages로 호스팅됩니다.
