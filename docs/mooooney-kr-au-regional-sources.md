# Mooooney 한국·호주 지역·임금 자료 조사 노트

조사일: 2026-12-11 (KST) · 대상: `mooooney.html`의 지역 선택·직업별 임금 표시
원칙: 실제 공식 출처에서 확인한 수치만 넣고, 지역×직업 교차 자료가 없으면 추정하지 않는다.

## 1. 한국 (KR)

### (a) 17개 시도 × 6개 직업 교차 임금 — 공개 공식 통계 없음
확인한 자료와 한계:

| 자료 | 공표 단위 | 지역 구분 | 직업 구분 |
|---|---|---|---|
| 고용노동부 「고용형태별노동실태조사」(2026년 「고용형태별노동실태조사」로 명칭 변경) | 전국 | 없음(공간범위 ‘전국’) | 있음(직업 중·소분류) |
| 임금직업포털(워크피디아) 맞춤형 임금정보 | 전국 | 없음(검색 조건 8종: 사업체 규모·산업·직업·학력·연령·성·근속연수·경력연수) | 있음 |
| 고용노동부 「시도별 임금·근로시간조사」(사업체노동력조사 부가조사) | 시도 | 있음(17개 시도) | 없음(지역 전체 상용근로자) |
| 통계청 「지역별고용조사」 | 시도·시군구 | 있음 | 취업자 수·임금 **구간별** 분포만(직업별 평균임금 없음) |

→ 결론: 17개 시도 × 6개 직업의 **임금 교차표는 공개된 공식 통계에 없다.** 따라서 지역을 골라도 그 지역의 직업별 임금은 표시하지 않고, 전국 직업 임금과 그 지역 전체 임금을 분리해 보여준다.
- 근거 링크
  - 고용형태별노동실태조사 공간범위(전국): https://www.data.go.kr/data/3069915/fileData.do
  - 워크피디아 임금정보 사용가이드(검색 조건 8종, 지역 없음): https://pt/c/a/retrieveCstmWageSrch.do → https://www.wagework.go.kr/pt/c/a/retrieveCstmWageSrch.do
  - 지역별고용조사 임금수준별 구성비(2025년 상반기): https://mods.go.kr/board.es?act=view&bid=211&list_no=439006&mid=a10301030100

### (b) 17개 시도 전체 임금 — 있음 (채택)
- 출처: 고용노동부, 「2026년 4월 시도별 임금·근로시간조사」(사업체노동력조사 부가조사)
- 발표: 2026-09-30 보도자료 「2026년 8월 사업체노동력조사 및 2026년 4월 시도별 임금·근로시간조사 결과」
- 기준: 2026년 4월, 상용근로자 1인 이상 사업체의 **상용근로자 1인당 월평균 임금총액**(세전, 정액+초과+특별급여)
- 전국 값: 4,294천원 (보도자료 주석: 시도별 평균치가 아니라 전국 사업체 기준)
- URL: https://laborstat.moel.go.kr/lsm/bbs/selectBbsDetail.do?bbsId=LSS106&bbsSn=1322 (보도자료 PDF 포함)

| 시도 | 임금총액(천원) | 시도 | 임금총액(천원) |
|---|---:|---|---:|
| 서울 | 4,852 | 강원 | 3,561 |
| 부산 | 3,741 | 충북 | 4,043 |
| 대구 | 3,583 | 충남 | 4,422 |
| 인천 | 3,899 | 전북 | 3,521 |
| 광주 | 3,567 | 전남 | 3,898 |
| 대전 | 3,850 | 경북 | 4,000 |
| 울산 | 4,545 | 경남 | 4,050 |
| 세종 | 4,224 | 제주 | 3,408 |
| 경기 | 4,309 | 전국 | 4,294 |

- 비고 1: 2026년 7월 전남광주통합특별시 출범. 이 자료는 2026년 4월 기준이라 **광주·전남을 따로** 표시한다(사이트에도 각주로 명시).
- 비고 2: 사이트의 한국 직업별 임금(예: 간호사 333만원)은 고용보험 보수총액 신고 기준으로, 위 시도별 임금총액(사업체노동력조사)과 **통계·모집단이 다르다.** 두 값을 한 카드에서 섞지 않고, 카드마다 출처와 기준을 따로 적었다.

## 2. 호주 (AU)

### (a) 8개 주·준주 × 6개 직업 교차 임금 — 공개 발표자료 없음
- ABS 「Employee Earnings and Hours, Australia」(구 6306.0, May 2025, 2026-01-23 공표): 직업별 임금과 주·준주별 임금을 **각각** 공표. 직업 × 주·준주 교차표는 공개 data cube에 없다.
- ABS 「Employee earnings」(6337.0, August 2025, 2025-12-12 공표): 주·준주별 중위 주급(직업 구분 없음)과 직업별 분포(전국)를 각각 공표.
- ABS Earnings guide: “Detailed occupation data broken down further by employer and demographic characteristics are available from Microdata and TableBuilder … or through a customised data request.” → 교차표는 TableBuilder/마이크로데이터(등록 기관) 또는 맞춤 요청으로만 제공.
→ 결론: 무료 공개 자료에 직업×주·준주 교차 임금표가 없다. 사이트는 전국 직업 임금(EEH 2025-05, 정규직 비관리직 주당 중위)과 주·준주 전체 임금(Employee earnings 2025-08, 전체 근로자 주당 중위)을 분리 표시한다.
- 근거 링크
  - EEH: https://www.abs.gov.au/statistics/labour/earnings-and-working-conditions/employee-earnings-and-hours-australia/latest-release
  - Employee earnings: https://www.abs.gov.au/statistics/labour/earnings-and-working-conditions/employee-earnings/latest-release
  - TableBuilder/마이크로데이터: https://www.abs.gov.au/statistics/microdata-tablebuilder/available-microdata-tablebuilder/employee-earnings-and-hours-australia

### (b) 8개 주·준주 전체 임금 — 있음 (채택)
- 출처: ABS, 「Employee earnings, August 2025」(cat. 6337.0), “Median weekly earnings in main job, by state and territory”
- 기준: 2025년 8월, 전체 근로자(정규·비정규 포함, 파트타임 포함) 본업 주당 중위임금, 세전
- 전국 중위: $1,425

| 주·준주 | 주당 중위($) | 주·준주 | 주당 중위($) |
|---|---:|---|---:|
| NSW | 1,464 | SA | 1,300 |
| VIC | 1,380 | TAS | 1,300 |
| QLD | 1,439 | ACT | 1,600 |
| WA | 1,500 | NT | 1,510 |

- 참고 대안(채택하지 않음): ABS EEH May 2025 “All employees, average weekly total cash earnings” by state — NSW 1,630.90 / VIC 1,574.50 / QLD 1,615.80 / SA 1,437.80 / WA 1,710.40 / TAS 1,389.00 / NT 1,817.80 / ACT 1,820.50 / Australia 1,611.10 (평균, 전 직원).
  - 중위·최신 기준을 우선해 Employee earnings(Aug 2025)를 채택했고, 평균값은 쓰지 않았다.

## 3. 기존 국가 재확인
| 국가 | 지역 수 | 구성 | 조치 |
|---|---:|---|---|
| 미국 | 51 | 50개 주 + 워싱턴 D.C. | 유지 |
| 영국 | 11 | 잉글랜드 9개 지역 + 웨일스 + 스코틀랜드 | 유지(북아일랜드 미포함, 기존 자료 범위 그대로) |
| 캐나다 | 13 | 10개 주 + 3개 준주 | 유지 |
| 일본 | 47 | 47개 도도부현 | 유지 |
| 한국 | 17 | 17개 시도(2026년 4월 기준) | 신규 |
| 호주 | 8 | 6개 주 + 2개 준주(ACT·NT) | 신규 |

## 4. 데이터 구조 (향후 확장)
```js
c.reg[occId][regionId] = { median | mean | monthly, ... }   // 지역별 직업 임금(있으면 자동 사용)
c.regAll[regionId]     = { monthly } (KR) / { median } (AU)  // 지역 전체 임금(직업 구분 없음)
c.regAllMeta           = { stat, unit, label, pop, note }
c.regAllSrc            = { org, survey, ref, updated, url }
c.noRegOcc             = { title, body, sources[] }          // 공식 교차 통계 부재 사유(팝업)
```
- `regSpec(c, occ, regionId)`가 `c.reg[occ][regionId]`를 찾으면 그 값을 그대로 표시하고(현재 미국·영국·캐나다·일본),
  없으면 `null`을 반환해 결과 화면이 전국 직업 임금 + `c.regAll[regionId]` 카드로 나누어 표시한다.
- 나중에 한국·호주에 지역별 직업 임금을 추가하면(예: `C.KR.reg.nurse["서울"] = {…}`) 코드 수정 없이 자동으로 그 값이 표시된다.
