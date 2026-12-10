# AGENTS.md

## 목표

전민규의 학술 CV를 `mingyujeon_cv.yaml` 하나로 관리하고 RenderCV로 PDF를 만든다. CV는 지원서·심사에 그대로 제출되므로, 항목 하나하나가 실제 기록과 맞는 것이 가장 중요하다.

## 구조

사용자가 보는 파일은 원본 YAML과 결과 PDF 둘뿐이다. 근거 자료는 `sources/`에만 두고, 폴더 맨 위에 다른 생성물이나 작업 파일을 남기지 않는다. 어디를 봐야 할지 헷갈리기 때문이다.

- `mingyujeon_cv.yaml`: 유일한 원본. 섹션은 `personal_details`, `education`, `awards`, `publications`, `presentations`이다. 끝의 `design`에는 테마와 템플릿이, `settings.render_command`에는 출력 위치가 있다.
- `Mingyu_Jeon_CV.pdf`: 렌더링 결과. Git에서 제외되며 직접 고치지 않는다.
- `.rendercv/`: PDF를 만드는 데 필요한 중간 Typst 파일. Git에서 제외된다.
- `pyproject.toml`, `uv.lock`, `.python-version`: `uv run`이 RenderCV 버전을 고정하는 데 쓴다.
- `sources/`: CV 항목의 근거 자료. Git에서 제외되어 이 PC에만 있다(GitHub에 올리지 않는다). `presentation_search.md`·`international_presentation_search.md`는 2026-09 발표 검색 결과와 CV 반영 여부, `abstracts/`는 학회 초록집·프로그램(ESWW 2025, ISWI 2026, ML-Helio 2025, KAS 2026 가을), `mail_review/`는 메일 캡처다. 새 항목을 확인할 때 내려받은 초록집 등도 여기에 학회·연도가 드러나는 이름으로 둔다.

## 렌더링

```powershell
$env:PYTHONUTF8 = '1'; uv run rendercv render mingyujeon_cv.yaml
```

결과는 `Mingyu_Jeon_CV.pdf`. Markdown·HTML·PNG는 YAML 설정에서 끄고 있다. `PYTHONUTF8`이 없으면 Windows CP949 환경에서 완료 표시를 출력하다가 `UnicodeEncodeError`가 난다.

폴더를 옮긴 뒤 `uv trampoline failed to canonicalize script path`가 나면 가상환경에 옛 Python 경로가 남은 것이다. `uv sync --locked --reinstall` 후 다시 렌더링한다. 일반 `uv sync --locked`로는 실행 파일이 다시 만들어지지 않는다.

## 항목을 추가·수정할 때

- 논문·발표는 DOI, 학회 프로그램, 초록집 같은 출처로 확인한 내용만 넣는다. 확인하지 못한 값은 추측해 채우지 말고 사용자에게 알린다. 잘못된 저자 순서나 날짜는 그대로 제출되기 때문이다.
- 저자 목록에서 본인은 `"#underline[Mingyu Jeon]"`으로 표기한다.
- 각 섹션은 최신순이다. 날짜는 `"YYYY-MM"`, 발표의 `journal`은 `"학회명 연도, Oral|Poster"` 형식을 따른다. 주변 항목의 표기와 맞춘다.
- 디자인을 바꿨다면 렌더링한 PDF를 열어 레이아웃이 깨지지 않았는지 본다.

## 완료 기준

렌더링이 오류 없이 끝나고, 바뀐 항목이 PDF에 의도대로 나타난다. 커밋 메시지는 무엇을 추가·수정했는지 영어 한 줄로 쓴다(기존 이력과 같은 방식).
