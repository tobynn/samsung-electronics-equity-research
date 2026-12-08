# [삼성전자 기업분석 포트폴리오]

**2026년 12월 8일 보강 | 실적 기준 2026년 3분기보고서**

메모리·파운드리·모바일·디스플레이·전장의 산업과 사업을 나누어 분석하고, 연결 재무제표와 기존 DCF·RIM·PER 모델의 연결을 점검했다.

## [먼저 읽기]

| 자료 | 내용 |
| --- | --- |
| [기업분석 보고서](report/FINAL_REPORT.md) | 산업, 부문별 사업, 실적, 전망, 비교기업, 세 가지 가치평가, 위험 |
| [사업과 가치평가 추가 분석](research/SEGMENT_AND_VALUATION_DETAIL.md) | 제품별 동인, SOTP 준비, PER 선정 절차, 자본과 현금 검증 |
| [수치 확인 스크립트](scripts/check_report_20261208.py) | 기존 JSON과 보고서의 산술 점검 및 자본 차이 표시 |
| [기존 Q3 모델 데이터](data/q3_valuation.json) | 2026년 11월 모델의 가정과 계산 결과 |
| [과거 보고서](report/ARCHIVE_PRE_EXPANSION_20261208.md) | 보강 이전 보고서, 과거 기준일의 추정치 |

## [평가 상태]

**현재 투자의견과 목표주가는 재산정 전까지 보류한다.** 이전의 BUY와 356,500원은 2026년 11월 2일 기준 주가와 당시 가정에 따른 역사적 결과다. 11월 16일 분기보고서에 공개된 지배주주 자본과 금융자산을 반영하지 않았고, RIM의 2026년 말 자본 입력과 2027년 기초 자본에 15조원의 차이가 확인됐다. 연말 현금·주주환원·종류주식 분모를 대사하기 전까지 이전 수치를 현재 목표가로 쓰지 않는다.

2026년 9월 말 지배주주 자본은 605.444조원, 비지배지분은 8.668조원이다. [3분기보고서](https://images.samsung.com/kdp/ir/business-report/2026_3Q_Interim_Business_Report_kr.pdf#page=52)에서 확인할 수 있다. 기존 Excel과 PDF는 이전 버전으로, 최신 보고서와 숫자가 다를 수 있다.

## [공시 감지]

[설정된 workflow](.github/workflows/disclosure-watch.yml)는 DART 공시 접수를 확인하고 [공시 기록](report/DISCLOSURE_UPDATE_LOG.md)과 [구조화 데이터](data/disclosure_watch.json)를 갱신하도록 작성됐다. DART API 키와 실행 권한 등 설정이 필요하다. 모델의 입력이나 목표주가를 자동으로 검증·변경하지 않는다. [자동화 안내](research/AUTOMATION.md)

검증 실행: `python scripts/check_report_20261208.py`. 경고는 해결해야 할 항목을 표시하며 목표주가의 정확성을 보증하지 않는다.
