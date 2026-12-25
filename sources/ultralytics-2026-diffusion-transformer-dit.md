---
title: "Diffusion Transformer (DiT)"
type: article
year: 2026
category: llms
raw_path: raw/articles/ultralytics-2026-diffusion-transformer-dit.md
raw_filename: "ultralytics-2026-diffusion-transformer-dit.md"
source_collection: external
author: "Ultralytics"
url: "https://www.ultralytics.com/ko/glossary/diffusion-transformer-dit"
publisher: "www.ultralytics.com"
tags: [dit, transformer, diffusion, video-generation]
---

## 한 줄 요약 (One-line Summary)

DiT의 패치 분할과 조건 전달을 작은 코드로 보여 주고 텍스트와 영상에 맞춰 토큰을 구성한 사례를 소개한다.

## 1. 자료 정보 (Document Information)

Ultralytics의 한국어 [DiT 용어집](https://www.ultralytics.com/ko/glossary/diffusion-transformer-dit)이다. 원 논문과 후속 생성 모델을 구분해 설명한다.

## 2. 주요 기여 (Key Contributions)

DiT는 노이즈를 줄이는 단계에서 Transformer로 위치별 예측을 계산하는 신경망이다. 글은 이미지 압축 방식과 학습 목표를 각각 선택할 수 있다고 설명한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

작동 방식 절의 예제는 4채널 32×32 격자를 2×2 패치로 분할한다. 너비 384인 토큰 256개가 나온다. 각 토큰이 다른 토큰을 얼마나 참고할지 정하는 연산이 self-attention이다. 예제의 게이트는 초기값이 0이므로 이 연산의 결과를 입력에 더해도 값이 바뀌지 않는다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

| 사례 | 입력 처리 방식 |
|---|---|
| DiT-XL/2 | 256×256 이미지에서 256개, 512×512 이미지에서 1,024개 토큰 사용 |
| Stable Diffusion 3 | 텍스트와 이미지에 별도 가중치를 적용하고 함께 attention 계산 |
| Sora | 영상의 시간과 공간을 따라 패치를 만들어 길이가 다른 영상을 처리 |

## 5. 한계와 향후 과제 (Limitations and Future Work)

코드는 attention 경로만 보여 준다. 온전한 블록은 MLP에도 별도의 게이트를 사용한다. 토큰 쌍의 수와 모델 전체의 연산량은 증가율이 다르므로 비용은 원 논문 표 4를 기준으로 비교한다.

## 6. 관련 연구 (Related Work)

[[llms/peebles-2022-scalable-diffusion-models-with-transformers|DiT]]의 실험은 이미지 클래스가 조건이다. [[physical-ai/nvidia-2025-cosmos-world-foundation-model-platform|Cosmos]]는 영상에 맞춰 블록을 확장했다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| MMDiT | 텍스트와 이미지를 각각 변환한 뒤 두 종류의 토큰이 서로를 참조하도록 설계한 구조 |
| 시공간 패치 | 영상의 시간과 공간 범위를 지정해 나눈 단위 |
