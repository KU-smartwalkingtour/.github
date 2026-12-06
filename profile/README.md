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

<p align="center">
  <a href="https://raw.githubusercontent.com/KU-smartwalkingtour/.github/main/assets/tobe-architecture.png">
    <img src="https://raw.githubusercontent.com/KU-smartwalkingtour/.github/main/assets/tobe-architecture.png" alt="KU Smart Walking Tour To-Be 아키텍처: Edge, API Gateway, 도메인별 Lambda 4개, data-access Lambda Layer, 도메인별 DynamoDB 테이블" width="100%">
  </a>
  <br><sub>이미지를 누르면 원본 크기로 볼 수 있어요</sub>
</p>

| 도메인 | 구분 | 맡는 일 | 포트 (data-access Layer) | 데이터 |
|---|---|---|---|---|
| **course-catalog** | CORE | 코스 검색·상세, 경로 좌표, 최근 본 코스 기록 | `CourseStore` · `GpxStore` | COURSE_DATA (읽기), S3 GPX |
| **user-activity** | CORE | 관심 코스, 최근 본 코스, 걷기 기록(원자적·멱등 처리) | `UserCourseStore` · `WalkLog` | USER_COURSE, IDEMPOTENCY |
| **identity** | GENERIC | 가입·로그인·프로필·탈퇴, Cognito Post-Confirmation 트리거 | `UserProfileStore` | USER_TABLE, Cognito User Pool |
| **safety-info** | SUPPORTING | 날씨·대기질·주변 병원 (timeout 3s, circuit breaker로 외부 API 장애 격리) | `SafetyCache` | SAFETY_CACHE (TTL 캐시) |

- **Edge**: CloudFront 커스텀 도메인 + AWS WAF(rate limit, 관리형 규칙). API Gateway 원본 URL은 공개하지 않습니다.
- **API Gateway**: JWT Authorizer와 Throttling을 앞단에서 처리합니다.
- **IAM**: 함수마다 자기 도메인 테이블에만 권한을 줍니다. Layer 코드는 공유하지만 실행 권한은 호출한 Lambda의 IAM을 따릅니다.

## 👥 팀

<p>
  <a href="https://github.com/alpoxdev"><img src="https://github.com/alpoxdev.png" width="64" height="64" alt="alpoxdev" style="border-radius:50%"></a>
  <a href="https://github.com/galgalrobot"><img src="https://github.com/galgalrobot.png" width="64" height="64" alt="galgalrobot" style="border-radius:50%"></a>
  <a href="https://github.com/gicks04"><img src="https://github.com/gicks04.png" width="64" height="64" alt="gicks04" style="border-radius:50%"></a>
  <a href="https://github.com/seungwoo1209"><img src="https://github.com/seungwoo1209.png" width="64" height="64" alt="seungwoo1209" style="border-radius:50%"></a>
</p>

<p align="center"><sub>🌿 Konkuk University · Seoul, South Korea</sub></p>
