# 위키 해설과 도식 개선 계획

## 현황과 문제

기준 커밋 `25738d05`에서 `wiki/*/*.md` 중 assets와 overviews를 빼고 `![[assets/`가 없는 문서를 세었다. 전체 363편 중 131편이다. 이 수치는 표준 이미지 임베드 유무만 나타낸다. 각 문서에 도식이 필요한지는 본문과 그림을 함께 읽어 판단한다.

| 자료 | 전체 | 표준 임베드 없음 |
|---|---:|---:|
| 저장소 | 97 | 73 |
| 기사 | 121 | 49 |
| 영상 | 24 | 8 |
| 리포트 | 3 | 1 |
| 논문 | 118 | 0 |

- 수집 단계에서 PDF 캡션 검출 실패는 오류로 끝난다. 기사에서는 전체 화면 한 장도 후보로 센다. 두 경우 모두 본문만으로 설명할 수 있는 관계와 실제로 유실된 정보를 구별해야 한다.
- 작성 지침은 이미 교재식 풀이와 표를 요구한다. 다만 원본 그림의 승인과 복제에 초점이 있어, 독자가 놓치기 쉬운 관계를 찾아 설명하고 원문에서 확인하는 절차가 빠져 있다.
- PaperBanana 문서의 역할 표는 누가 무엇을 하는지 알려 준다. 그림을 고칠 때 어느 단계까지 되돌아가는지 보려면 여러 행과 종료 조건을 함께 읽어야 한다. 원본 후보는 수동 저장 대상이며 승인되지 않았다.
- `build_loop_diagrams.py`는 한 기사 전용이다. 기존 그림 검사는 추출본과 사본의 정합을 본다. 새 도식을 여기에 섞으면 원문 그림으로 오인하거나 검증을 건너뛸 수 있다.

## 도구 선택

`find-skills`로 skills.sh 순위를 확인한 뒤 `npx skills find diagram-design`과 `npx skills find excalidraw`로 찾았다. 아래는 조사 시점 수치다.

| 후보 | 설치 / GitHub 별 | 적용 판단 |
|---|---:|---|
| [cathrynlavery/diagram-design](https://skills.sh/cathrynlavery/diagram-design/diagram-design) | 44.9K / 81,759 | [설계 지침](https://github.com/cathrynlavery/diagram-design/blob/main/skills/diagram-design/SKILL.md)의 관계 우선 선택, 강조점 제한, 불필요한 선 생략을 적용한다. |
| [github/awesome-copilot의 excalidraw-diagram-generator](https://skills.sh/github/awesome-copilot/excalidraw-diagram-generator) | 35.4K / 42,080 | 이미 설치되어 있다. 요소와 관계를 먼저 추출하는 방식은 유용하다. 편집용 JSON을 배포하려면 별도 내보내기가 필요하다. |

두 저장소는 MIT 라이선스다. 원본 스킬 설치 명령은 각각 `npx skills add cathrynlavery/diagram-design@diagram-design`, `npx skills add github/awesome-copilot@excalidraw-diagram-generator`다. 이번에는 설계 원칙을 write-wiki에 맞게 적용하고 자체 SVG 생성기를 쓴다. 외부 설치나 원문 전송 없이 같은 입력으로 같은 파일을 만들고, Obsidian과 정적 사이트의 기존 이미지 경로를 공유한다.

## 단계별 구현과 완료 기준

1. **분석과 계획**. 적용 범위는 신규 및 갱신 문서와 기존 시범 문서 한 편이다. 원본은 기존 승인 절차를 지키고, 해설 도식은 이해를 도울 때 한 편에 최대 한 장 자동으로 추가한다.
2. **생성과 검증**. `diagrams/{stem}.json`에 관계, 한글 설명, 근거 위치와 sources의 발췌를 둔다. 순서, 반복, 분기를 구별해 `wiki/assets/{stem}/explanation.svg`를 생성한다. 근거 누락, 만료된 SVG, 다른 문서의 경로, 캡션 누락을 검사한다. 기존 문서와 원본 그림은 그대로 통과해야 한다.
3. **수집과 작성 연결**. 기사와 PDF의 인계 메시지, 저장소와 영상 절차, 공통 작성 스킬과 템플릿을 맞춘다. 독자가 놓칠 관계와 근거를 먼저 확인한다. 원본으로 충분하면 읽는 법을 설명하고, 수치 비교에는 표를 쓴다. 도식을 생략해도 본문에서 작동 방식과 적용 범위를 설명한다.
4. **시범 적용과 회귀 검증**. PaperBanana의 반복 범위를 원문 README와 대조해 해설과 도식을 추가한다. 미승인 원본을 그대로 두고 재생성 일치, 위키 검사, 배포 경로의 정적 빌드와 실제 렌더링을 확인한다.

자동 검사는 발췌의 존재와 파일 정합을 확인한다. 화살표가 원문의 인과관계나 순서를 바꾸지 않았는지는 작성자가 원문과 대조한다.
