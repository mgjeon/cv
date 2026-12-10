# AGENTS.md

## 목표

전민규의 학술 CV를 `mingyujeon_cv.yaml` 하나로 관리하고 RenderCV로 PDF를 만든다. CV는 지원서·심사에 그대로 제출되므로, 항목 하나하나가 실제 기록과 맞는 것이 가장 중요하다.

## 구조

- `mingyujeon_cv.yaml`: 유일한 원본. 섹션은 `personal_details`, `education`, `awards`, `publications`, `presentations`이고, 끝의 `design`에 테마와 템플릿이 있다.
- `rendercv_output/`: 생성물. Git에서 제외되며 직접 고치지 않는다.
- `tmp/`: 학회 프로그램·메일 캡처 같은 로컬 확인 자료(`.git/info/exclude`로 무시됨). 항목 근거로 참고할 수 있다.
- `analysis_output/`, `gong_bq4_30d_gifs/`: CV와 무관한 다른 작업의 로컬 파일(무시됨). CV 근거가 아니므로 쓰지 않는다.

## 렌더링

```powershell
$env:PYTHONUTF8 = '1'; uv run rendercv render mingyujeon_cv.yaml
```

결과는 `rendercv_output/Mingyu_Jeon_CV.pdf`. 경로 오류가 나면 `README.md`의 `uv sync --locked --reinstall`을 따른다.

## 항목을 추가·수정할 때

- 논문·발표는 DOI, 학회 프로그램, 초록집 같은 출처로 확인한 내용만 넣는다. 확인하지 못한 값은 추측해 채우지 말고 사용자에게 알린다. 잘못된 저자 순서나 날짜는 그대로 제출되기 때문이다.
- 저자 목록에서 본인은 `"#underline[Mingyu Jeon]"`으로 표기한다.
- 각 섹션은 최신순이다. 날짜는 `"YYYY-MM"`, 발표의 `journal`은 `"학회명 연도, Oral|Poster"` 형식을 따른다. 주변 항목의 표기와 맞춘다.
- 디자인을 바꿨다면 렌더링한 PDF를 열어 레이아웃이 깨지지 않았는지 본다.

## 완료 기준

렌더링이 오류 없이 끝나고, 바뀐 항목이 PDF에 의도대로 나타난다. 커밋 메시지는 무엇을 추가·수정했는지 영어 한 줄로 쓴다(기존 이력과 같은 방식).
