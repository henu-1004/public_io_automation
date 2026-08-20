# List Engineering Automation — Public UI Prototype

I/O Engineering 데이터를 이용한 List Engineering 자동화 도구의 **공개 가능한 GUI와 계층 구조**를 정리한 저장소입니다.

실제 회사 자료, Excel Template, 장비별 Rule, Module/Channel Allocation 및 Terminal Mapping 구현은 포함하지 않습니다.

![Public GUI prototype](docs/images/gui-preview.png)

## 공개 범위

```text
PySide6 GUI
→ 입력 파일 및 출력 폴더 검증
→ Application Boundary
→ Engineering Core Interface
→ Private Core (not included)
```

포함된 내용:

- Excel Drag & Drop과 파일 선택
- 출력 폴더 선택
- 예시 Spare 비율 입력
- Validate / Generate 흐름
- Status / Log 표시
- GUI와 Core 사이의 Request / Result Interface

포함하지 않는 내용:

- 실제 I/O 및 Termination 자료
- 회사 Template과 로고
- 실제 Module 모델 및 선정 Rule
- Unit / Channel Allocation
- Terminal Mapping과 프로젝트별 예외
- 회사 내부 Validation과 Excel Writer

## 실행

```powershell
python -m pip install -r requirements.txt
python src/main.py
```

`Generate Demo`는 공개용 응답만 표시하며 실제 Engineering 결과를 생성하지 않습니다.

## 구조

```text
src/
├─ main.py
├─ application.py
├─ gui/
│  ├─ main_window.py
│  └─ drop_area.py
└─ core/
   ├─ interface.py
   └─ README.md
```

## 설계 목적

- GUI: 사용자 입력과 상태 표시
- Application: GUI 요청을 Core 호출 형태로 변환
- Core Interface: 입력과 결과의 공개 가능한 계약
- Private Core: Rule 처리와 Excel 생성 — 비공개

## Disclaimer

이 저장소는 Portfolio 및 UI 구조 공유를 위한 Public Prototype입니다. 실제 산업 프로젝트의 데이터나 Engineering Rule을 제공하지 않습니다.
