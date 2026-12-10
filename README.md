# OrderLab — Python CI/CD 실습

가격·수량 계산부터 CSV 매출 집계, FastAPI 주문 API, GitHub Pages 정적 보고서 배포까지 구현

## 포함된 단계

1. **Level 1** — 주문 소계 계산과 정상/경계/예외 테스트
2. **Level 2** — 할인율 검증 및 배송비 규칙 (50,000원 이상 무료 배송)
3. **Level 3** — CSV 매출 집계, pytest fixture와 임시 파일 테스트
4. **Level 4** — FastAPI 주문 생성/조회 API와 TestClient 검증
5. **Level 5** — HTML 통계 보고서 생성 및 GitHub Pages 배포

## 로컬 실행 (Windows PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
ruff check .
ruff format --check .
python -m pytest -q
python generate_report.py
```

PowerShell에서 가상환경 실행이 차단되면 현재 터미널에서 `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`를 실행한 뒤 활성화 명령을 다시 실행하세요.

## GitHub Actions

Push와 Pull Request에서 Ruff와 pytest 검사가 실행됩니다. `main` 브랜치에 Push된 경우 검사가 모두 통과해야 GitHub Pages 배포가 실행됩니다.

저장소의 **Settings → Pages → Build and deployment → Source**를 **GitHub Actions**로 설정하세요. 배포가 성공하면 Actions의 deploy 작업 요약에 사이트 주소가 표시됩니다.

## 프로젝트 구조

```
.github/workflows/ci.yml
orderlab/
  __init__.py
  pricing.py
  csv_report.py
  api.py
tests/
  conftest.py
  test_pricing.py
  test_csv_report.py
  test_api.py
  test_report.py
data/sample_orders.csv
generate_report.py
requirements-dev.txt
pyproject.toml
```


<!-- CI workflow retrigger: fresh Pages artifact for deployment. -->
