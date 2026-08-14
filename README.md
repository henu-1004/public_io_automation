# List Engineering Automation

I/O Engineering 데이터를 기반으로 반복적인 List Engineering 작업을 자동화하는 프로젝트입니다.

Engineering Data를 읽고 Rule을 적용하여 Module / Channel / Terminal 정보를 처리하고, 기존 형식의 Termination List를 생성·검증하는 흐름을 구현하는 것을 목표로 합니다.

> 이 Repository는 Portfolio / 기술 공유를 위한 Public 버전으로, 실제 회사 프로젝트 데이터와 내부 Engineering Rule은 포함하지 않습니다. > 추후 공개가능한 범위로 프로젝트 마무리 및 정리 후 업데이트 예정

## 목표

- I/O Engineering Data 처리 자동화
- Engineering Rule과 Excel 처리 로직 분리
- Module / Channel / Terminal Mapping
- 기존 Excel Template 기반 결과 생성
- 자동 처리와 Manual 판단 영역 구분
- 기본적인 Validation 제공

## 기본 흐름

```text
I/O Data
    +
Reference Data
    +
Rule Configuration
        ↓
Parsing / Normalization
        ↓
Rule Processing
        ↓
Allocation / Mapping
        ↓
Validation
        ↓
Termination List
```

## 개발 방향

Excel Row / Column을 직접 이어 붙이는 방식보다 입력 데이터를 내부 데이터 형태로 변환한 뒤 Business Rule을 적용하고 마지막 단계에서 Excel에 출력하는 구조를 지향합니다.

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

현재는 실제 업무 자동화 과정에서 얻은 일반적인 설계 아이디어를 기반으로 기능을 정리하고 있습니다.

## 기술 스택

- Python
- openpyxl
- pandas

향후 필요 시:

- PySide / PyQt
- Test Framework

## 주요 개발 원칙

- Rule과 Excel 처리 로직 분리
- 확인되지 않은 값은 임의로 자동 확정하지 않음
- Validation을 별도 단계로 처리
- 기존 출력 Template 형식 유지
- 필요한 수준만 추상화하고 과도한 설계를 피함

## Example Data

이 Repository의 예제 데이터와 Rule은 실제 프로젝트 자료가 아닌 **Synthetic / Anonymized Data**를 사용합니다.

예:

```text
Real Project Data   → 포함하지 않음
Actual Rule Mapping → 포함하지 않음
Synthetic Example   → 포함 가능
Generic Logic       → 포함 가능
```

실제 장비명, 프로젝트명, 고객정보, Tag 구성, Drawing, 회사 내부 Reference 및 Project-specific Rule은 공개하지 않습니다.

## 향후 검토

- Revision / Change 비교
- Allocation 상태 관리
- Validation 강화
- Regression Test
- GUI
- Synthetic Example 확대

## Disclaimer

이 Repository는 실제 산업 프로젝트의 전체 Engineering Rule을 제공하기 위한 것이 아닙니다.

업무 과정에서 얻은 일반적인 소프트웨어 설계 및 자동화 방식만 재구성한 Portfolio용 프로젝트입니다.
