---
title: "U-Net"
type: article
year: 2026
category: llms
raw_path: raw/articles/ultralytics-2026-u-net.md
raw_filename: "ultralytics-2026-u-net.md"
source_collection: external
author: "Ultralytics"
url: "https://www.ultralytics.com/ko/glossary/u-net"
publisher: "www.ultralytics.com"
tags: [u-net, segmentation, diffusion]
---

## 한 줄 요약 (One-line Summary)

U-Net의 두 경로가 어디서 합쳐지는지 배열 크기로 추적하고 픽셀 분할과 이미지 생성에서 달라지는 출력을 비교한다.

## 1. 자료 정보 (Document Information)

Ultralytics의 한국어 [U-Net 용어집](https://www.ultralytics.com/ko/glossary/u-net)이다. 원형과 패딩을 적용한 코드 예제를 함께 다룬다.

## 2. 주요 기여 (Key Contributions)

인코더는 해상도를 낮춰 넓은 범위의 정보를 모은다. 디코더는 해상도를 복원하며 인코더에서 전달받은 정보를 이용해 각 경계의 위치를 찾는다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

Skip connection은 인코더가 저장한 출력을 디코더에 전달하는 경로다. 이 글의 한 단계짜리 코드에서는 두 배열의 가로와 세로를 맞춘 다음 채널 방향으로 이어 붙인다.

| 지점 | 공간 크기 | 채널 수 |
|---|---|---|
| 인코더의 첫 출력 | 128×128 | 16개 |
| 가장 낮은 해상도 | 64×64 | 32개 |
| 해상도를 높인 직후 | 128×128 | 16개 |
| 두 경로를 결합한 직후 | 128×128 | 32개 |
| 마지막 클래스 점수 | 128×128 | 2개 |

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

실제 적용 사례 절은 현미경 영상의 세포 윤곽, 위성 영상의 토지 피복, 산업 검사에서의 균열을 예로 든다. 변형 모델 절에 따르면 Stable Diffusion 1.x에서는 각 위치의 노이즈를 예측하는 데 같은 구조를 사용한다.

## 5. 한계와 향후 과제 (Limitations and Future Work)

코드는 패딩을 적용해 출력 크기를 유지한다. 원 논문은 패딩 없이 합성곱을 수행하므로 출력이 더 작다. 클래스별 마스크만으로는 맞닿은 같은 종류의 물체에 서로 다른 번호를 부여하기 어렵다.

## 6. 관련 연구 (Related Work)

[[llms/rombach-2022-high-resolution-image-synthesis-with-latent|LDM]]은 이미지 압축기와 U-Net을 구별하고 텍스트를 참조하는 경로도 보여 준다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| U-Net | 해상도를 낮추는 경로와 높이는 경로 사이에 같은 단계끼리 연결을 둔 신경망 |
| 3D U-Net | 입체 영상을 분할하도록 연산을 3차원으로 확장한 모델 |
