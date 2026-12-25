---
title: "U-Net: Convolutional Networks for Biomedical Image Segmentation"
type: paper
year: 2015
category: llms
raw_path: raw/papers/ronneberger-2015-u-net-convolutional-networks-for-biomedical.pdf
raw_filename: "ronneberger-2015-u-net-convolutional-networks-for-biomedical.pdf"
source_collection: external
authors: "Olaf Ronneberger, Philipp Fischer, Thomas Brox"
arxiv_id: "1505.04597"
url: "https://arxiv.org/pdf/1505.04597"
tags: [u-net, segmentation, convolution, biomedical-imaging]
figures:
  - id: fig01
    label: Figure 1
    kind: figure
    file: assets/ronneberger-2015-u-net-convolutional-networks-for-biomedical/fig01.png
    raw: raw/papers/ronneberger-2015-u-net-convolutional-networks-for-biomedical-figures/fig01.png
    caption: "인코더에서 복사한 각 해상도의 정보를 잘라 디코더와 결합하는 U-Net 구조"
    page: 2
    bbox_norm: [0.2104, 0.1387, 0.7953, 0.4343]
    strategy: caption-region
    curated: false
  - id: fig02
    label: Figure 2
    kind: figure
    file: assets/ronneberger-2015-u-net-convolutional-networks-for-biomedical/fig02.png
    raw: raw/papers/ronneberger-2015-u-net-convolutional-networks-for-biomedical-figures/fig02.png
    caption: "주변부를 거울처럼 반사해 입력 타일을 채우고 중심 영역의 분할 결과를 잇는 방법"
    page: 3
    bbox_norm: [0.2952, 0.1239, 0.7103, 0.2967]
    strategy: caption-region
    curated: false
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/ronneberger-2015-u-net-convolutional-networks-for-biomedical/fig03.png
    raw: raw/papers/ronneberger-2015-u-net-convolutional-networks-for-biomedical-figures/fig03.png
    caption: "HeLa 세포 원본과 정답, 분할 마스크, 경계 픽셀의 가중치 지도"
    page: 5
    bbox_norm: [0.2227, 0.1377, 0.7828, 0.244]
    strategy: caption-region
    curated: false
  - id: fig04
    label: Figure 4
    kind: figure
    file: assets/ronneberger-2015-u-net-convolutional-networks-for-biomedical/fig04.png
    raw: raw/papers/ronneberger-2015-u-net-convolutional-networks-for-biomedical-figures/fig04.png
    caption: "위상차 현미경과 미분 간섭 현미경 영상에 표시한 세포 분할 결과"
    page: 7
    bbox_norm: [0.2133, 0.1377, 0.7922, 0.244]
    strategy: caption-region
    curated: false
  - id: tab01
    label: Table 1
    kind: table
    file: assets/ronneberger-2015-u-net-convolutional-networks-for-biomedical/tab01.png
    raw: raw/papers/ronneberger-2015-u-net-convolutional-networks-for-biomedical-figures/tab01.png
    caption: "전자현미경 영상 분할 대회의 세 오류 지표와 순위"
    page: 6
    bbox_norm: [0.2527, 0.6961, 0.7478, 0.8441]
    strategy: table-region
    curated: false
  - id: tab02
    label: Table 2
    kind: table
    file: assets/ronneberger-2015-u-net-convolutional-networks-for-biomedical/tab02.png
    raw: raw/papers/ronneberger-2015-u-net-convolutional-networks-for-biomedical-figures/tab02.png
    caption: "두 세포 데이터셋에서 U-Net과 다른 방법의 평균 IoU"
    page: 7
    bbox_norm: [0.3479, 0.3393, 0.6525, 0.4505]
    strategy: table-region
    curated: false
---

## 한 줄 요약 (One-line Summary)

U-Net은 시야를 넓히는 경로와 경계의 위치를 복원하는 경로를 해상도별로 연결해 현미경 영상의 픽셀마다 클래스를 예측한다.

## 1. 자료 정보 (Document Information)

Ronneberger, Fischer, Brox가 2015년에 발표한 [생의학 영상 분할 논문](https://arxiv.org/pdf/1505.04597)이다. 전자현미경 영상의 신경 구조와 광학현미경 영상의 세포를 분할했다.

## 2. 주요 기여 (Key Contributions)

기존 방식은 픽셀마다 주변을 잘라 분류하므로 이웃한 입력에서 같은 연산을 반복했다. U-Net은 한 번에 여러 위치를 예측한다. 넓은 영역에서 물체를 구별할 단서를 얻고 얕은 층에 남아 있는 위치 정보를 다시 사용한다.

## 3. 방법론 및 아키텍처 (Methodology and Architecture)

그림 1과 2절에서 인코더는 3×3 합성곱을 두 번 적용한 뒤 2×2 최대 풀링으로 가로와 세로를 절반씩 줄인다. 해상도를 낮출 때마다 채널은 두 배가 된다. 디코더는 가로와 세로를 두 배로 키우고 2×2 합성곱으로 채널을 절반으로 줄인다.

Skip connection은 인코더의 중간 출력을 대응하는 디코더에 직접 전달하는 연결이다. 디코더는 두 배열의 공간 크기를 맞춘 뒤 채널 방향으로 이어 붙인다. 합성곱을 두 번 더 적용하고 마지막 단계에서 1×1 합성곱으로 클래스별 점수를 만든다.

원형은 패딩을 쓰지 않아 572×572픽셀을 받아 가운데 388×388픽셀을 분할한다. 1절 그림 2에서는 입력 타일을 겹치되 출력 영역을 맞붙이고 영상 가장자리의 빈 부분은 반사한 입력으로 채운다.

3절에서는 조직이 움직이는 모습을 탄성 변형으로 모사한다. 서로 맞닿은 세포 사이의 좁은 배경에는 큰 가중치를 부여하므로 그 경계를 놓치면 손실이 커진다.

## 4. 주요 결과와 벤치마크 (Key Results and Benchmarks)

4절 표 1과 표 2는 서로 다른 과제를 다룬다. IoU는 예측 영역과 정답 영역의 교집합 면적을 합집합 면적으로 나눈 값이다.

| 데이터 | 학습 이미지 | 결과 |
|---|---|---|
| 전자현미경 신경 구조 | 512×512픽셀 30장 | 일곱 방향으로 회전한 입력의 예측을 평균해 warping error 0.0003529, Rand error 0.0382 |
| PhC-U373 | 일부에만 정답이 있는 35장 | 평균 IoU 0.9203, 2위 0.83 |
| DIC-HeLa | 일부에만 정답이 있는 20장 | 평균 IoU 0.7756, 2위 0.46 |

## 5. 한계와 향후 과제 (Limitations and Future Work)

전자현미경 시험에서 U-Net은 warping error가 가장 낮았지만 Rand error와 픽셀 오류에서는 다른 방법이 앞섰다. 적은 이미지로 얻은 결과에는 증강과 경계 가중치의 효과가 함께 반영돼 있다. 생성 모델과 직접 비교한 실험은 없다.

## 6. 관련 연구 (Related Work)

[[llms/rombach-2022-high-resolution-image-synthesis-with-latent|LDM]]은 U자형 구조로 각 위치의 노이즈를 예측한다. 원 논문의 픽셀별 분류와 출력의 의미가 다르다.

## 7. 용어집 (Glossary)

| 용어 | 뜻 |
|---|---|
| Contracting path | 해상도를 낮추며 각 위치가 참고할 수 있는 영역을 넓히는 경로 |
| Expanding path | 해상도를 높이며 세부 위치를 복원하는 경로 |
| Overlap-tile | 인접한 입력 타일의 일부를 겹쳐 출력 경계까지 충분한 주변 정보를 확보하는 방법 |

## 8. 그림 후보 (Figure Candidates)

| id | page | caption | strategy | 추천 |
|---|---|---|---|---|
| fig01 | 2 | 인코더에서 복사한 각 해상도의 정보를 잘라 디코더와 결합하는 U-Net 구조 | caption-region | ★ wiki 권장 (구조) |
| fig02 | 3 | 주변부를 거울처럼 반사해 입력 타일을 채우고 중심 영역의 분할 결과를 잇는 방법 | caption-region | 보관 |
| fig03 | 5 | HeLa 세포 원본과 정답, 분할 마스크, 경계 픽셀의 가중치 지도 | caption-region | 보관 |
| fig04 | 7 | 위상차 현미경과 미분 간섭 현미경 영상에 표시한 세포 분할 결과 | caption-region | 보관 |
| tab01 | 6 | 전자현미경 영상 분할 대회의 세 오류 지표와 순위 | table-region | 보관 |
| tab02 | 7 | 두 세포 데이터셋에서 U-Net과 다른 방법의 평균 IoU | table-region | 보관 |
