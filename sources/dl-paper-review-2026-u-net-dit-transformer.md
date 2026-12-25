---
title: "U-Net 없는 확산 모델? DiT가 Transformer로 갈아탄 이유"
type: video
year: 2026
category: llms
raw_path: raw/videos/dl-paper-review-2026-u-net-dit-transformer.md
raw_filename: "dl-paper-review-2026-u-net-dit-transformer.md"
source_collection: external
channel: "딥러닝논문읽기모임"
url: "https://www.youtube.com/watch?v=B7_ht9TDtIE"
duration: "PT38M3S"
tags: [dit, diffusion, transformer]
---

## 한 줄 요약 (One-line Summary)

이 발표는 패치 크기를 바꾸면 파라미터 수가 비슷해도 이미지 한 장을 처리하는 연산량이 달라진다는 사실로 DiT의 확장 실험을 설명한다.

## 1. 자료 정보 (Document Information)

딥러닝논문읽기모임이 2026년 11월 23일 공개한 [38분 3초 분량의 발표](https://www.youtube.com/watch?v=B7_ht9TDtIE)다. 자막의 언어 표시는 ko이고 실제로 수집한 문장은 영어다.

## 2. 주요 기여 (Key Contributions)

03분 17초부터 파라미터 수가 입력 해상도에 따른 계산 차이를 반영하기 어려운 이유를 설명한다. DiT는 이미지 생성 과정의 노이즈 예측에 Transformer를 사용하는 구조다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

| 영상 시점 | 설명 |
|---|---|
| [08분 27초](https://www.youtube.com/watch?v=B7_ht9TDtIE&t=507s) | 압축한 이미지를 패치로 나누고 토큰에 위치 정보를 더한다 |
| [10분 30초](https://www.youtube.com/watch?v=B7_ht9TDtIE&t=630s) | 조건을 별도로 참조하는 방법과 블록 안의 정규화에 반영하는 방법을 비교한다 |
| [16분 33초](https://www.youtube.com/watch?v=B7_ht9TDtIE&t=993s) | 패치를 작게 나눠 연산량을 늘리는 실험을 설명한다 |

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

17분 11초에는 순전파 연산량과 FID 사이의 음의 상관관계를 소개한다. FID는 생성 이미지와 실제 이미지의 특징 분포 사이의 거리다. 18분 46초부터는 작은 모델의 샘플링 횟수를 늘린 경우와 큰 모델의 횟수를 줄인 경우를 비교한다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

발표는 원 논문을 해설한다. 별도의 재현 실험으로 집계하지 않으며 수치와 모델 이름은 논문에서 대조한다.

## 6. 관련 연구 (Related Work)

[[llms/peebles-2022-scalable-diffusion-models-with-transformers|DiT 원 논문]]의 그림 8과 그림 10이 각각 두 실험에 해당한다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| 모델 연산량 | 신경망을 한 번 통과할 때 필요한 연산량 |
| 샘플링 연산량 | 이미지 한 장을 생성하면서 반복한 신경망 연산의 총량 |
