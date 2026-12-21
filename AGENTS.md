# AGENTS.md

## 목표

전민규의 제출용 학술 CV는 `mingyujeon_cv.yaml` 하나로 관리하고 RenderCV로 PDF를 만든다. 웹페이지의 보충 기록은 `supplementary.yaml`에서 별도로 관리한다. 항목 하나하나가 실제 기록과 맞는 것이 가장 중요하다.

## 구조

사용자가 보는 파일은 두 YAML과 결과 PDF다. 근거 자료는 `sources/`에만 두고, 폴더 맨 위에 다른 생성물이나 작업 파일을 남기지 않는다.

- `mingyujeon_cv.yaml`: 제출용 PDF의 유일한 원본. 섹션은 `personal_details`, `education`, `awards`, `publications`, `presentations`이다. 끝의 `design`에는 테마와 템플릿이, `settings.render_command`에는 출력 위치가 있다.
- `supplementary.yaml`: 웹 전용 학력 상세, 실무, 교육·멘토링, 연수, 학술 활동, 행사 참가, 봉사, 수상·장학 및 기타 활동 기록. 공개할 정보만 넣는다.
- `tools/render_supplementary.py`: 웹 전용 YAML을 Google Sites 본문에 복사할 서식 있는 HTML로 변환한다.
- `Mingyu_Jeon_CV.pdf`: 렌더링 결과. Git에서 제외되며 직접 고치지 않는다.
- `.rendercv/`: PDF를 만드는 데 필요한 중간 Typst 파일과 웹용 HTML. Git에서 제외된다.
- `pyproject.toml`, `uv.lock`, `.python-version`: `uv run`이 RenderCV 버전을 고정하는 데 쓴다.
- `sources/`: CV 항목의 근거 자료. Git에서 제외되어 이 PC에만 있다(GitHub에 올리지 않는다). `presentation_search.md`·`international_presentation_search.md`는 2026-09 발표 검색 결과와 CV 반영 여부, `abstracts/`는 학회 초록집·프로그램(ESWW 2025, ISWI 2026, ML-Helio 2025, KAS 2026 가을), `mail_review/`는 메일 캡처다. 새 항목을 확인할 때 내려받은 초록집 등도 여기에 학회·연도가 드러나는 이름으로 둔다.

## 렌더링

```powershell
$env:PYTHONUTF8 = '1'; uv run rendercv render mingyujeon_cv.yaml
```

결과는 `Mingyu_Jeon_CV.pdf`. Markdown·HTML·PNG는 YAML 설정에서 끄고 있다. `PYTHONUTF8`이 없으면 Windows CP949 환경에서 완료 표시를 출력하다가 `UnicodeEncodeError`가 난다.

폴더를 옮긴 뒤 `uv trampoline failed to canonicalize script path`가 나면 가상환경에 옛 Python 경로가 남은 것이다. `uv sync --locked --reinstall` 후 다시 렌더링한다. 일반 `uv sync --locked`로는 실행 파일이 다시 만들어지지 않는다.

## 웹 보충 기록

공개 페이지는 https://www.mgjeon.com/cv 이다. 맨 위 PDF는 Drive의 기존 `CV.pdf`를 임베드한다. PDF 교체 시 기존 파일 ID와 권한을 유지한다. 하단 글은 별도이며 로컬 렌더링이나 Git 푸시만으로 게시되지 않는다.

```powershell
$env:PYTHONUTF8 = '1'; uv run --locked python tools/render_supplementary.py
```

- `supplementary.yaml`의 각 항목은 `date`, `name`과 선택적 `detail`, `url`로 구성한다. 날짜는 `YYYY.MM`, `YYYY.MM.DD–DD`, `YYYY.MM–YYYY.MM`, `YYYY.MM–Present` 등으로 적는다. 수업조교는 학기로 표시한다.
- 진행 중인 활동을 먼저 두고 종료일 최신순으로 정리한다. 전 연도 항목을 접지 않고 표시한다. 보충 영역에는 별도 표제나 연락처를 반복하지 않고 Education부터 시작한다. 본문은 검은색, 섹션 제목과 링크는 PDF와 같은 파란색(#004f90)으로 표시한다. 항목명은 굵게 쓰고 링크에는 밑줄을 긋는다. 가운뎃점으로 구분하지 않는다. 학회 참가 여부는 공동저자 명단만으로 추정하지 않는다. 여러 역할이 겹치는 행사는 같은 기록을 중복 기재하지 않는다.
- 기존 [웹 CV](https://www.mgjeon.com/cv)의 개편 전 원본은 로컬 `sources/mgjeon_cv_2026-12-21_before.html`에 보관한다. 행사별 고정 주소를 우선하며, 확인되지 않은 링크는 생략한다.
- `.rendercv/supplementary.html`에서 항목과 링크를 확인한다. 웹에 반영할 때는 기존 Google Sites CV 페이지에서 PDF 아래 보충 영역만 수정한다. 페이지 자체 스크롤로 읽을 수 있도록 Chrome에서 렌더링된 HTML 본문 전체를 복사한 뒤 Google Sites 기본 텍스트 상자에 서식을 유지해 붙여넣는다. 별도 스크롤이 생기는 코드 삽입은 사용하지 않는다. 게시 전에 다른 페이지의 미게시 변경이 없는지 확인하고, 게시 후 공개 페이지에서 PDF와 보충 영역을 모두 확인한다.

## PDF 항목을 추가·수정할 때

- 논문·발표는 DOI, 학회 프로그램, 초록집 같은 출처로 확인한 내용만 넣는다. 확인하지 못한 값은 추측해 채우지 말고 사용자에게 알린다. 잘못된 저자 순서나 날짜는 그대로 제출되기 때문이다.
- 저자 목록에서 본인은 `"#underline[Mingyu Jeon]"`으로 표기한다.
- 각 섹션은 최신순이다. 날짜는 `"YYYY-MM"`, 발표의 `journal`은 `"학회명 연도, Oral|Poster"` 형식을 따른다. 주변 항목의 표기와 맞춘다.
- 디자인을 바꿨다면 렌더링한 PDF를 열어 레이아웃이 깨지지 않았는지 본다.

## 완료 기준

변경한 원본만 렌더링하고 해당 PDF 또는 웹 결과에서 바뀐 항목을 확인한다. 웹 게시를 요청받은 경우 로컬 결과와 공개 반영 여부를 구분해 보고한다. 커밋 메시지는 무엇을 추가·수정했는지 영어 한 줄로 쓴다(기존 이력과 같은 방식).
