---
title: "[논문리뷰] Scalable Diffusion Models with Transformers (DiT)"
type: article
year: 2023
category: llms
raw_path: raw/articles/kimjy99-2023-scalable-diffusion-models-with-transformers.md
raw_filename: "kimjy99-2023-scalable-diffusion-models-with-transformers.md"
source_collection: external
author: "kimjy99"
url: "https://kimjy99.github.io/%EB%85%BC%EB%AC%B8%EB%A6%AC%EB%B7%B0/dit/"
publisher: "kimjy99.github.io"
tags: [diffusion, dit, transformer]
---

## 한 줄 요약 (One-line Summary)

이 리뷰는 이미지 압축부터 각 위치의 노이즈를 예측하기까지 DiT가 배열의 모양을 바꾸는 과정과 조건을 전달하는 네 방법을 설명한다.

## 1. 자료 정보 (Document Information)

kimjy99가 2023년 6월 18일 공개한 [DiT 논문 리뷰](https://kimjy99.github.io/%EB%85%BC%EB%AC%B8%EB%A6%AC%EB%B7%B0/dit/)다. 원 논문의 수식과 설계 선택을 따라간다.

## 2. 주요 기여 (Key Contributions)

이미지 압축과 패치 분할을 구별한다. Latent는 인코더가 원본 이미지를 압축한 표현이다. DiT는 노이즈가 섞인 이 표현을 여러 패치로 나눠 Transformer로 처리한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

패치 분할 절에서 256×256×3 이미지의 latent는 32×32×4다. 패치 한 변을 절반으로 줄이면 가로와 세로에 각각 두 배의 패치가 생긴다. 따라서 블록의 폭을 유지해도 처리할 토큰은 네 배가 된다.

| 블록 구성 | 시점과 클래스의 전달 경로 |
|---|---|
| In-context | 두 조건을 토큰으로 만들어 입력에 추가한다 |
| Cross-attention | 이미지 토큰이 별도의 두 조건 토큰을 참조한다 |
| adaLN | 두 조건으로 정규화한 값을 확대하거나 이동한다 |
| adaLN-Zero | 잔차 경로의 기여도도 조절하며 초기에는 입력을 그대로 전달한다 |

출력 절에서는 각 토큰을 패치의 위치별 예측으로 바꾼다. 입력 채널이 4개라면 노이즈와 분산을 각각 4개 채널에 담아 총 8개 채널로 재배열한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

실험 절은 배치 크기 256, 학습률 0.0001, AdamW를 사용한 설정을 소개한다. 모델 크기 네 종류에 패치 크기 세 종류를 조합한다. 이어서 모델의 순전파 비용과 이미지 한 장을 생성하는 데 드는 비용을 구별한다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

결과의 세부 수치는 이미지로 제시돼 있다. 수치와 평가 조건은 원 논문의 표 2와 표 4에서 확인한다.

## 6. 관련 연구 (Related Work)

[[llms/peebles-2023-scalable-diffusion-models-with-transformers|DiT 학회판]]과 [[llms/rombach-2022-high-resolution-image-synthesis-with-latent|LDM]]을 함께 읽으면 이미지 압축기가 맡는 역할을 구별할 수 있다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| Patchify | 격자를 겹치지 않는 패치로 나누고 각 패치를 벡터 하나로 바꾸는 단계 |
| adaLN-Zero | 조건으로 잔차 경로의 배율을 조절하고 이 배율을 0으로 초기화하는 방식 |
