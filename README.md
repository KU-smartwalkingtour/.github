# .github

KU Smart Walking Tour 조직의 공용 설정과 브랜드 자산을 둡니다.

- `profile/README.md`: [조직 첫 화면](https://github.com/KU-smartwalkingtour)에 보이는 소개
- `assets/`: 로고(`logo.svg`, `logo.png`), 조직 아바타(`avatar.png`, 정사각형), README 배너(`banner.svg`: 픽셀 아트 애니메이션, `banner.png`: 정지 화면)
- `assets/banners/`: 레포별 애니메이션 배너(`<레포 이름>.svg`, 정지 화면 `.png`). 각 레포 README 맨 위에서 이 파일을 불러옵니다
- `scripts/gen_banner.py`: 배너 생성기. `python3 scripts/gen_banner.py assets/logo.png <출력 폴더>`로 조직·레포 배너를 한 번에 만듭니다. 문구는 파일 안 `BANNERS`에서 고칩니다 (macOS Tahoma Bold 폰트로 픽셀 제목을 만듭니다)
