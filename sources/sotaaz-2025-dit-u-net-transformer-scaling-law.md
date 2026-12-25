---
title: "DiT: U-Net 버리고 Transformer 쓰니까 Scaling Law가 적용됐다 (Sora 기반기술)"
type: article
year: 2025
category: llms
raw_path: raw/articles/sotaaz-2025-dit-u-net-transformer-scaling-law.md
raw_filename: "sotaaz-2025-dit-u-net-transformer-scaling-law.md"
source_collection: external
author: "Sotaaz"
url: "https://sotaaz.com/post/dit-diffusion-transformers"
publisher: "sotaaz.com"
tags: [diffusion, dit, u-net]
---

## 한 줄 요약 (One-line Summary)

공개된 도입부는 U-Net이 여러 해상도에서 얻은 위치 정보를 결합한다는 점에서 출발해 DiT의 규모 확대 실험을 소개한다.

## 1. 자료 정보 (Document Information)

SOTAAZ Lab이 2025년 12월 2일 게시한 [DiT 해설](https://sotaaz.com/post/dit-diffusion-transformers)이다. 공개 범위는 1.1절과 1.2절 제목까지다.

## 2. 주요 기여 (Key Contributions)

저자는 이미지 분할에서 출발한 U-Net이 생성 모델에 쓰인 배경을 설명하고 모델 규모에 따른 품질 변화를 비교 과제로 제시한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

1.1절에서 skip connection은 해상도를 낮추기 전에 얻은 정보를 복원 경로로 전달하는 연결이다. U-Net은 이 경로를 통해 여러 크기에서 본 정보를 함께 활용한다. DiT는 이미지 생성 중 노이즈를 예측하는 신경망에 Transformer를 사용한다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

도입부는 DiT의 규모를 늘리면 품질이 개선된다고 설명한다. 공개 범위에는 직접 검토할 수 있는 수치 표가 없다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

유료 구간의 실험과 코드는 확인하지 않았다. 도입부의 U-Net 성능 향상이 둔화한다는 설명은 두 계열의 학습 비용을 맞춘 비교로 검증해야 한다.

## 6. 관련 연구 (Related Work)

[[llms/peebles-2022-scalable-diffusion-models-with-transformers|DiT 논문]]의 그림 8은 DiT 안에서 여러 구성을 비교한다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| Multi-scale processing | 해상도를 달리해 세부 위치와 넓은 영역의 정보를 함께 사용하는 방법 |
