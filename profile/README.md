<p align="center">
  <img src="https://raw.githubusercontent.com/KU-smartwalkingtour/.github/main/assets/banner.png" alt="KU Smart Walking Tour" width="100%">
</p>

<p align="center">
  <b>날씨와 공기까지 살펴, 오늘 걷기 좋은 길을 찾아 주는 도보 여행 서비스</b><br>
  건국대학교 학생 팀이 만들고 운영합니다.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/React_Native-Expo-000020?style=flat-square&logo=expo&logoColor=white">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white">
  <img src="https://img.shields.io/badge/Node.js-20-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white">
  <img src="https://img.shields.io/badge/SST-v3-E27152?style=flat-square&logo=sst&logoColor=white">
  <img src="https://img.shields.io/badge/AWS_Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white">
  <img src="https://img.shields.io/badge/DynamoDB-4053D6?style=flat-square&logo=amazondynamodb&logoColor=white">
  <img src="https://img.shields.io/badge/Cognito-DD344C?style=flat-square&logo=amazoncognito&logoColor=white">
</p>

---

## 🚶 무엇을 하나요

| | 기능 | 설명 |
|:-:|---|---|
| 🗺️ | **코스 검색** | 두루누비·서울 두드림길 공공데이터로 내 주변 걷기 코스를 찾아요 |
| ☀️ | **날씨 · 대기질** | 기상청 단기예보와 에어코리아 대기오염 정보로 지금 걷기 좋은지 알려줘요 |
| 👣 | **산책 기록** | 최근 본 코스와 걸은 기록을 모아 다시 찾기 쉽게 해요 |
| 🏥 | **주변 병원 안내** | 걷다가 불편할 때 가까운 의료기관 정보를 보여줘요 |

## 🧭 저장소

| 저장소 | 설명 | 스택 |
|---|---|---|
| [**serverless-api**](https://github.com/KU-smartwalkingtour/serverless-api) | AWS 서버리스 백엔드 API (운영 중) | SST v3 · Lambda · API Gateway · DynamoDB · Cognito |
| 🔒 [application](https://github.com/KU-smartwalkingtour/application) | 모바일 앱 (iOS · Android) | React Native · Expo · Naver Map |
| 🔒 [api-server](https://github.com/KU-smartwalkingtour/api-server) | 초기 Express 백엔드 (서버리스 이전) | Express · Sequelize · PostgreSQL |
| 🔒 [2026-2-SWA-term-project](https://github.com/KU-smartwalkingtour/2026-2-SWA-term-project) | 소프트웨어아키텍처 텀 프로젝트: 백엔드 헥사고날 리팩터링 설계 | draw.io · Markdown |

## 🏗️ 아키텍처 한눈에

```mermaid
flowchart LR
  App["📱 Mobile App<br/>React Native · Expo"] -->|HTTPS| APIGW["API Gateway<br/>(HTTP API)"]
  APIGW --> Auth["Cognito<br/>Authorizer"]
  APIGW --> L["λ Lambda<br/>Courses · User · Weather · Medical"]
  L --> DDB[("DynamoDB")]
  L --> S3[("S3<br/>GPX")]
  L --> SES["SES"]
  L --> EXT["공공데이터 API<br/>기상청 · 에어코리아 · 두루누비 · 국립중앙의료원"]
```

## 👥 팀

<p>
  <a href="https://github.com/alpoxdev"><img src="https://github.com/alpoxdev.png" width="64" height="64" alt="alpoxdev" style="border-radius:50%"></a>
  <a href="https://github.com/galgalrobot"><img src="https://github.com/galgalrobot.png" width="64" height="64" alt="galgalrobot" style="border-radius:50%"></a>
  <a href="https://github.com/gicks04"><img src="https://github.com/gicks04.png" width="64" height="64" alt="gicks04" style="border-radius:50%"></a>
  <a href="https://github.com/seungwoo1209"><img src="https://github.com/seungwoo1209.png" width="64" height="64" alt="seungwoo1209" style="border-radius:50%"></a>
</p>

<p align="center"><sub>🌿 Konkuk University · Seoul, South Korea</sub></p>
