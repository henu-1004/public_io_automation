# List Engineering Automation

산업 자동제어 업무에서 I/O List를 기반으로 Module, Channel, Terminal 정보를 구성하고, 기존 Excel 형식의 Termination List 초안을 생성·검증하기 위한 Python 기반 자동화 프로젝트입니다.

반복적인 Excel 입력을 줄이는 것뿐 아니라, **Engineering Rule로 자동 결정할 수 있는 값과 Engineer의 검토가 필요한 값을 구분하는 것**을 목표로 합니다.

> 실제 회사 자료와 Engineering Core는 비공개입니다. 이 저장소에는 공개 가능한 GUI, 계층 구조, Core Interface와 Demo 동작만 포함합니다.

![Public GUI prototype](docs/images/gui-preview.png)

## 해결하려는 문제

기존 작업에서는 I/O List의 신호를 확인하고, 신호 조건에 맞는 Module을 선택한 뒤 Unit·Channel·Terminal 정보를 Excel에 반복 입력합니다.

- 입력과 Reference가 여러 Sheet에 분산됨
- Module Capacity와 Spare를 함께 고려해야 함
- 프로젝트별 Rule과 수동 판단이 섞여 있음
- 기존 Excel Template과 서식을 유지해야 함
- 원본과 결과 사이의 불일치를 사람이 검토해야 함

이를 다음 데이터 처리 흐름으로 구조화하고 있습니다.

```text
I/O List
→ Parsing / Normalization
→ Rule Matching
→ Module Planning
→ Unit / Channel Allocation
→ Terminal Mapping
→ Validation
→ Existing Excel Template Output
```

## 전체 구조

```text
PySide6 GUI
        ↓
Application Boundary
        ↓
Engineering Core Interface
        ↓
Private Engineering Core
├─ Rule Processing
├─ Module / Channel Allocation
├─ Terminal Mapping
├─ Validation
└─ Excel Template Writer
```

GUI가 실제 Engineering Rule을 직접 알지 않도록 사용자 화면, 요청 경계, 업무 처리 Core의 책임을 분리했습니다.

## 현재 진행 상태

| 영역 | 현재 상태 |
| --- | --- |
| GUI 입력·Drag & Drop·Log | Public Prototype 구현 |
| GUI / Core Interface 분리 | Public 구현 |
| 입력 Workbook 및 출력 경로 검증 | Public Demo 구현 |
| Module 추천 및 Termination 초안 | Private Prototype 구현 |
| 기존 Excel Template 서식 보존 | Private Prototype 검증 |
| 미확정 Rule 경고와 Engineer 검토 | 개발 중 |
| Revision / 기존 배치 유지 | 향후 검토 |

`Generate Demo`는 입력 흐름과 Application Boundary만 확인하며 실제 Engineering 결과를 생성하지 않습니다.

## 이 저장소에서 확인할 수 있는 것

- PySide6 기반 Desktop GUI
- Excel Drag & Drop과 파일 선택
- 출력 폴더와 예시 Spare 비율 입력
- Validate / Generate Demo 흐름
- Status / Log 표시
- GUI와 Core 사이의 Request / Result 데이터 구조
- Private Core가 교체 가능하도록 분리한 Application Boundary
- 공개 범위에 대한 기본 자동 테스트

## 공개하지 않는 것

- 실제 I/O 및 Termination 자료
- 회사 Excel Template과 로고
- 실제 장비 모델 및 선정 Rule
- Unit / Channel Allocation 규칙
- Terminal Mapping과 프로젝트별 예외
- 회사 내부 Validation 및 Excel Writer 구현

## 프로젝트에서 수행한 작업

- 실제 업무 흐름을 입력·규칙·배치·출력 단계로 분해
- 기존 결과와 입력 자료를 비교해 Rule 후보와 오류 의심 사례 구분
- Template 기반 출력 방식과 GUI/Core 분리 구조 설계
- Spare 설정, Module 추천, Channel 배정 및 Termination 초안 Prototype 검증
- Public/Private 저장소를 분리해 공개 가능한 구조만 재구성

## 실행

```powershell
python -m pip install -r requirements.txt
python src/main.py
```

## 테스트

```powershell
pytest
```

Public 테스트는 Core Interface와 Demo Application Boundary가 실제 비공개 로직이나 파일을 생성하지 않는지 확인합니다.

## 저장소 구조

```text
docs/images/                 # 공개용 GUI Screenshot
src/
├─ main.py                   # GUI Entry Point
├─ application.py            # Public Demo Application Boundary
├─ gui/
│  ├─ main_window.py
│  └─ drop_area.py
└─ core/
   ├─ interface.py           # 공개 가능한 Request / Result 계약
   └─ README.md              # Private Core의 책임 설명
tests/                       # Public Boundary Test
```

## 다음 공개 목표

- Synthetic I/O 데이터와 가상 Rule 구성
- 일반화된 Module Capacity / Spare 계산 예제
- 실제 업무 Rule을 포함하지 않는 Allocation Demo
- 입력 오류와 Rule Matching 실패에 대한 Validation 예제
- Public Test 범위 확대

## Disclaimer

이 저장소는 Portfolio 및 구조 공유를 위한 Public Prototype입니다. 실제 산업 프로젝트의 데이터나 전체 Engineering Rule을 제공하지 않습니다.
