<p align="center">
  <img src="https://raw.githubusercontent.com/KU-smartwalkingtour/.github/main/assets/banner.svg" alt="KU Smart Walking Tour" width="100%">
</p>

<p align="center">
  건국대학교 학생 팀이 만들고 운영하는 도보 여행 서비스입니다.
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
| 🗺️ | **코스 검색** | 두루누비·서울둘레길 공공데이터 코스 300여 개 중에서 걷기 좋은 코스를 찾아요 |
| ☀️ | **날씨 · 대기질** | 기상청 날씨와 Open-Meteo 대기질 정보로 지금 걷기 좋은지 알려줘요 |
| 👣 | **산책 기록** | 최근 본 코스와 걸은 기록을 모아 다시 찾기 쉽게 해요 |
| 🏥 | **주변 병원 안내** | 걷다가 불편할 때 가까운 의료기관 정보를 보여줘요 |

## 🧭 저장소

| 저장소 | 설명 | 스택 |
|---|---|---|
| [**serverless-api**](https://github.com/KU-smartwalkingtour/serverless-api) | AWS 서버리스 백엔드 API (운영 중) | SST v3 · Lambda · API Gateway · DynamoDB · Cognito |
| 🔒 [application](https://github.com/KU-smartwalkingtour/application) | 모바일 앱 (iOS · Android) | React Native · Expo · Naver Map |
| 🔒 [api-server](https://github.com/KU-smartwalkingtour/api-server) | 초기 Express 백엔드 (서버리스 이전) | Express · Sequelize · PostgreSQL |
| 🔒 [2026-2-SWA-term-project](https://github.com/KU-smartwalkingtour/2026-2-SWA-term-project) | 소프트웨어아키텍처 텀 프로젝트: 백엔드 헥사고날 리팩터링 설계 | draw.io · Markdown |

## 🏗️ 아키텍처 (To-Be)

[텀 프로젝트](https://github.com/KU-smartwalkingtour/2026-2-SWA-term-project)에서 리팩터링하고 있는 목표 구조입니다. 기능은 그대로 두고, 백엔드를 **도메인별 Lambda 4개**와 **포트·어댑터(헥사고날) 데이터 접근 계층**으로 나눕니다. 함수마다 자기 테이블에만 IAM 권한을 줍니다.

```mermaid
flowchart LR
  App["📱 모바일 앱"] -->|HTTPS| Edge

  subgraph Edge["🌐 Edge"]
    direction TB
    CF["CloudFront<br/>커스텀 도메인"]
    WAF["AWS WAF<br/>rate limit · 관리형 규칙"]
  end

  Edge --> APIGW["API Gateway<br/>JWT Authorizer · Throttling"]

  subgraph Fn["λ 도메인별 Lambda · 핸들러 → 도메인 코어 → 포트"]
    direction TB
    CC["course-catalog<br/><sub>CORE</sub>"]
    UA["user-activity<br/><sub>CORE</sub>"]
    ID["identity<br/><sub>GENERIC</sub>"]
    SI["safety-info<br/><sub>SUPPORTING</sub>"]
  end

  APIGW --> CC & UA & ID & SI

  subgraph Layer["📦 Lambda Layer: data-access · 포트 ◁ 어댑터"]
    direction TB
    PC["CourseStore · GpxStore"]
    PU["UserCourseStore · WalkLog"]
    PI["UserProfileStore"]
    PS["SafetyCache"]
  end

  CC --> PC
  CC -. recordRecent .-> PU
  UA --> PU
  UA -. 코스 조회 · 읽기 전용 .-> PC
  ID --> PI
  SI --> PS

  PC --> T1[("COURSE_DATA")] & T2[("S3 GPX")]
  PU --> T3[("USER_COURSE")] & T4[("IDEMPOTENCY")]
  PI --> T5[("USER_TABLE")]
  PS --> T6[("SAFETY_CACHE<br/>TTL")]

  ID <--> COG["Cognito User Pool"]
  SI -- "timeout 3s · circuit breaker" --> EXT["외부 API<br/>기상청 · Open-Meteo 대기질 · 국립중앙의료원"]

  classDef cc fill:#0F766E,stroke:#5EEAD4,color:#fff
  classDef ua fill:#3730A3,stroke:#A5B4FC,color:#fff
  classDef id fill:#9F1239,stroke:#FDA4AF,color:#fff
  classDef si fill:#B45309,stroke:#FCD34D,color:#fff
  classDef port fill:#1F2937,stroke:#9CA3AF,color:#F9FAFB
  classDef db fill:#6D28D9,stroke:#C4B5FD,color:#fff
  classDef ext fill:#475569,stroke:#CBD5E1,color:#fff
  class CC cc
  class UA ua
  class ID id
  class SI si
  class PC,PU,PI,PS port
  class T1,T2,T3,T4,T5,T6 db
  class EXT,COG ext
```

| 도메인 | 맡는 일 | 데이터 |
|---|---|---|
| **course-catalog** | 코스 검색·상세, 경로 좌표 | COURSE_DATA (읽기), S3 GPX |
| **user-activity** | 관심 코스, 최근 본 코스, 걷기 기록(멱등 처리) | USER_COURSE, IDEMPOTENCY |
| **identity** | 가입·로그인·프로필·탈퇴 | USER_TABLE, Cognito |
| **safety-info** | 날씨·대기질·주변 병원 (외부 API 장애 격리) | SAFETY_CACHE (TTL 캐시) |

## 👥 팀

<p>
  <a href="https://github.com/alpoxdev"><img src="https://github.com/alpoxdev.png" width="64" height="64" alt="alpoxdev" style="border-radius:50%"></a>
  <a href="https://github.com/galgalrobot"><img src="https://github.com/galgalrobot.png" width="64" height="64" alt="galgalrobot" style="border-radius:50%"></a>
  <a href="https://github.com/gicks04"><img src="https://github.com/gicks04.png" width="64" height="64" alt="gicks04" style="border-radius:50%"></a>
  <a href="https://github.com/seungwoo1209"><img src="https://github.com/seungwoo1209.png" width="64" height="64" alt="seungwoo1209" style="border-radius:50%"></a>
</p>

<p align="center"><sub>🌿 Konkuk University · Seoul, South Korea</sub></p>
