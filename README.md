# List Engineering Automation

I/O List와 Engineering Reference를 기반으로 **Termination List 작성 과정을 자동화**하기 위한 프로젝트입니다.

현재 사람이 반복적으로 수행하는 데이터 확인, Rule 적용, Module / Channel / Terminal 매핑 작업을 분석하고 이를 Python 기반 자동화 로직으로 구현하는 것을 목표로 합니다.

## 목표

- Master I/O List 기반 Termination List 생성 자동화
- 기존 Termination List Excel 형식 유지
- 반복 입력 및 Reference 조회 작업 감소
- Engineering Rule과 Excel 처리 로직 분리
- 자동 처리하기 어려운 항목은 `Manual / Warning`으로 구분
- 생성 결과에 대한 기본적인 Validation 제공

## 기본 흐름

```text
Master I/O List
        +
Reference Data
        +
Engineering Rule
        ↓
Data Parsing / Normalization
        ↓
Rule Processing
        ↓
Module / Channel / Terminal Mapping
        ↓
Validation
        ↓
Termination List
```

## 현재 진행 단계

현재는 기존 List Engineering 업무와 실제 데이터를 분석하면서 Rule을 정리하는 초기 개발 단계입니다.

개발은 크게 다음 과정을 반복하며 진행합니다.

1. **Discovery**
   - 실제 I/O와 Termination 결과 비교
   - 대표 Signal End-to-End 추적
   - 필요한 데이터와 의사결정 지점 확인

2. **Rule Modeling**
   - 여러 Sample을 비교하여 Engineering Rule 정리
   - `Confirmed / Assumed / Unknown / Manual` 구분

3. **Prototype & Validation**
   - 확인된 Rule부터 구현
   - 기존 Termination 결과와 비교
   - 차이가 발생하면 Rule 또는 구현을 다시 검토

## 개발 방향

Excel Cell 위치에 Business Rule이 직접 묶이지 않도록 입력 데이터를 내부 데이터 형태로 변환한 뒤 처리하는 구조를 지향합니다.

```text
Excel Data
    ↓
Internal Data Model
    ↓
Business Rule
    ↓
Result
    ↓
Excel Writer
```

처음부터 복잡한 구조를 만들기보다는 실제 업무와 데이터 흐름을 확인하면서 필요한 수준까지 확장합니다.

또한 기존 Termination List 양식을 변경하지 않고, 검증된 Template에 필요한 값만 입력하는 방식을 우선합니다.

## 기술 스택

- Python
- openpyxl
- pandas (데이터 비교 및 분석이 필요한 경우)

## 향후 검토

Core Automation이 안정된 이후 필요에 따라 다음 기능을 검토합니다.

- Revision / Change 비교
- Module / Channel Allocation 관리
- Validation 및 Regression Test 강화
- Desktop GUI
- Drawing 데이터 연계
- OpenCV / OCR / Vision AI 기반 정보 추출

## Data & Security

실제 회사 Project Data, I/O List, Drawing, 고객 정보 및 Project-specific Engineering Rule은 Repository에 포함하지 않는 것을 원칙으로 합니다.

공개가 필요한 예제는 Synthetic / Anonymized Data를 사용합니다.

---

> 본 프로젝트는 현재 개발 중이며, 실제 Engineering Rule과 업무 요구사항을 확인하면서 구조와 구현 방식이 변경될 수 있습니다.
