---
title: "Scalable Diffusion Models with Transformers"
type: paper
year: 2023
category: llms
authors: "William Peebles, Saining Xie"
venue: "ICCV 2023"
arxiv_id: "2212.09748"
url: "https://openaccess.thecvf.com/content/ICCV2023/papers/Peebles_Scalable_Diffusion_Models_with_Transformers_ICCV_2023_paper.pdf"
raw_path: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers.pdf
raw_filename: "peebles-2023-scalable-diffusion-models-with-transformers.pdf"
source_collection: external
tags: [diffusion-model, transformer, latent-diffusion, image-generation, scaling]
source: peebles-2023-scalable-diffusion-models-with-transformers.md
figures:
  - id: fig03
    label: Figure 3
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig03.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig03.png
    caption: "노이즈가 섞인 latent부터 출력까지의 DiT 구조와 조건 주입 블록"
    page: 3
    bbox_norm: [0.0721,0.0695,0.9148,0.3601]
    strategy: caption-region
    curated: true
  - id: fig08
    label: Figure 8
    kind: figure
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/fig08.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/fig08.png
    caption: "40만 스텝 학습 후 순전파 연산량과 FID의 상관관계"
    page: 8
    bbox_norm: [0.0721,0.0803,0.4777,0.3184]
    strategy: caption-region
    curated: true
  - id: tab02
    label: Table 2
    kind: table
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/tab02.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/tab02.png
    caption: "ImageNet 256×256에서 모델별 생성 품질과 다양성"
    page: 9
    bbox_norm: [0.0722,0.0844,0.4788,0.3216]
    strategy: manual
    curated: true
  - id: tab03
    label: Table 3
    kind: table
    file: assets/peebles-2023-scalable-diffusion-models-with-transformers/tab03.png
    raw: raw/papers/peebles-2023-scalable-diffusion-models-with-transformers-figures/tab03.png
    caption: "ImageNet 512×512에서 모델별 생성 품질과 다양성"
    page: 9
    bbox_norm: [0.0722,0.3554,0.4788,0.5176]
    strategy: manual
    curated: true
---

## 요약

Diffusion Transformer(DiT)는 이미지에 섞인 노이즈를 예측하는 신경망을 Transformer로 구현한다. 핵심 실험은 같은 크기의 Transformer에 같은 해상도의 이미지를 주면서 패치 크기만 바꾼 비교다. 이미지를 더 작은 패치로 나누면 모델이 다룰 토큰 수와 토큰 사이의 연산은 늘어나지만 학습할 파라미터 수는 거의 그대로다. 저자들은 이 조건에서도 생성 품질이 좋아지는 것을 확인했다.

이 페이지는 William Peebles와 Saining Xie의 ICCV 2023 논문에서 각 실험이 무엇을 고정하고 무엇을 측정했는지 설명한다. 그림과 표 번호는 CVF가 공개한 학회판 11쪽을 기준으로 한다. [[llms/peebles-2022-scalable-diffusion-models-with-transformers|같은 논문의 arXiv판 해설]]에는 학회판 본문에서 부록으로 돌린 VAE 디코더 실험과 추가 생성 예시도 있다. [ICCV 2023 원문](https://openaccess.thecvf.com/content/ICCV2023/papers/Peebles_Scalable_Diffusion_Models_with_Transformers_ICCV_2023_paper.pdf)

## 배경

이미지 생성용 diffusion model은 학습할 때 원래 이미지에 양을 아는 노이즈를 더하고, 그 노이즈를 예측하도록 신경망을 훈련한다. 생성할 때는 무작위 노이즈에서 출발해 예측을 여러 번 적용한다. 학습 목표가 정해져 있어도 매 단계 예측을 담당할 신경망에는 여러 선택지가 있다. 당시 널리 쓰이던 U-Net은 공간 해상도를 줄였다가 복원하고, 같은 해상도의 층 사이를 연결해 세부 정보를 전달했다.

DiT는 [[llms/rombach-2022-high-resolution-image-synthesis-with-latent|Latent Diffusion]]의 두 단계 구성을 따른다. 첫 단계의 VAE는 이미지를 크기가 작은 격자로 압축하고 이 격자에서 픽셀 이미지를 복원한다. 압축된 표현이 latent다. 둘째 단계에서 DiT가 이 격자의 분포를 학습한다. 이미지 압축과 복원을 기존 VAE에 맡겼으므로 U-Net의 역할을 Transformer가 맡을 수 있는지 같은 종류의 입력에서 시험할 수 있다.

## 핵심 개념

**패치 크기는 Transformer가 한 번에 읽는 이미지의 범위를 정한다.** 256×256 RGB 이미지를 VAE로 압축하면 가로와 세로가 각각 32칸이고 채널이 4개인 격자가 된다. 패치 한 변이 4라면 가로 4칸, 세로 4칸에 걸친 네 채널의 값을 하나의 벡터로 바꾼다. 토큰 하나가 담당하는 범위는 원본 픽셀이 아니라 압축된 격자 위에서 잰다.

**Gflops는 순전파 한 번의 연산량을 10억 회 단위로 나타낸 값이다.** 같은 가중치를 입력 토큰마다 반복해서 적용하기 때문에 파라미터 수가 비슷해도 순전파 비용은 달라질 수 있다. 반대로 이미지 한 장을 생성하는 총비용을 알려면 모델의 순전파 비용과 노이즈 제거 단계를 몇 번 실행하는지 함께 봐야 한다.

FID는 실제 이미지 집합과 생성 이미지 집합의 특징 분포 사이의 거리다. 값이 낮을수록 두 분포가 가깝다. 논문은 주로 생성 이미지 5만 장으로 계산한 FID-50K를 사용하지만 샘플링 단계 수를 비교한 그림 10에서는 1만 장으로 계산한 FID-10K를 사용한다. 두 실험의 점수를 읽을 때는 평가에 쓴 이미지 수와 모델의 학습 스텝도 확인해야 한다.

## 방법

### 이미지에서 노이즈 예측까지

그림 3의 입력은 노이즈가 섞인 latent, 현재 노이즈 수준을 지정하는 확산 시점, 그리고 생성할 이미지의 클래스다. 모델은 latent를 겹치지 않는 정사각형 패치로 나눠 각각 한 토큰으로 바꾸고, 토큰에 위치 임베딩을 더한다. 이후 같은 길이의 토큰열이 여러 Transformer 블록을 통과한다.

![[assets/peebles-2023-scalable-diffusion-models-with-transformers/fig03.png]]
*Figure 3: 노이즈가 섞인 latent부터 출력까지의 DiT 구조와 조건 주입 블록 (Peebles와 Xie, 2023, p.3)*

마지막 블록 뒤에서는 토큰마다 원래 패치에 해당하는 크기의 출력을 만들고 이를 2차원 격자에 재배치한다. 출력 채널의 절반에는 예측한 노이즈를, 나머지 절반에는 역방향 확산 단계에 쓰는 대각 공분산 정보를 담는다. 이 출력을 바탕으로 한 단계 노이즈가 덜한 latent를 얻는다. 샘플링을 끝내면 VAE 디코더가 마지막 latent에서 픽셀 이미지를 복원한다.

그림 4의 입력 규격을 256×256 이미지에 적용하면 다음과 같다. 모델 이름에서 빗금 뒤 숫자가 패치 한 변의 길이다.

| 패치 한 변 | 32×32 격자를 나눈 모양 | Transformer 입력 |
|---|---|---:|
| 8칸 | 가로 4개 × 세로 4개 | 16토큰 |
| 4칸 | 가로 8개 × 세로 8개 | 64토큰 |
| 2칸 | 가로 16개 × 세로 16개 | 256토큰 |

패치 한 변을 절반으로 줄이면 가로와 세로의 패치 개수가 모두 두 배가 되므로 토큰은 네 배가 된다. 토큰마다 수행할 연산이 늘고 self-attention에서 서로 참조하는 위치도 늘어난다. 같은 XL 모델이라도 4칸 패치를 처리할 때는 29.1 Gflops, 2칸 패치를 처리할 때는 118.6 Gflops를 쓴다.

### 각 블록에 시간과 클래스를 전달하는 네 방식

모델은 같은 모양의 입력을 받아도 확산 시점과 클래스에 따라 다른 예측을 해야 한다. 예를 들어 노이즈가 많이 남은 단계와 윤곽이 드러난 단계에는 같은 보정량을 적용할 수 없다. 그림 5의 실험에서는 DiT-XL/2의 크기와 패치 규격을 고정하고 이 두 조건을 전달하는 방식만 바꿨다.

| 방식 | 조건이 예측에 반영되는 경로 | 순전파 연산량 |
|---|---|---:|
| In-context | 시간과 클래스를 토큰 두 개로 만들어 이미지 토큰열에 붙인다. 마지막에 조건 토큰을 제거한다 | 119.4 Gflops |
| Cross-attention | 이미지 토큰이 별도로 둔 조건 토큰 두 개를 참조하는 층을 추가한다 | 137.6 Gflops |
| adaLN | 시간과 클래스 임베딩을 더한 값으로 정규화 출력의 채널별 배율과 이동량을 구한다 | 118.6 Gflops |
| adaLN-Zero | adaLN에 더해 잔차 경로의 출력을 얼마나 더할지 정하는 배율도 조건에서 구한다 | 118.6 Gflops |

adaLN-Zero의 특징은 잔차 경로의 배율이 처음에는 0이라는 점이다. 따라서 학습 시작 시 각 블록의 출력은 입력과 같다. 학습하면서 어느 채널의 출력을 얼마나 더할지가 달라진다. 40만 스텝에서 이 방식의 FID는 조건을 토큰열에 붙인 방식의 절반에 가까웠다. 순전파 비용이 같은 adaLN보다도 낮은 FID를 기록해 이후 모델 크기 비교에는 adaLN-Zero를 사용했다.

### 크기 비교에서 고정한 조건

저자들은 모델의 깊이와 너비를 함께 조절한 네 구성에 세 가지 패치 크기를 결합했다. 표 1에서 순전파 비용을 비교할 때는 32×32 격자와 4칸 패치를 공통으로 사용한다. DiT-XL/2의 이름에서 XL은 이 표의 마지막 행을, 2는 그 행과 조합한 패치 규격을 가리킨다.

| 모델 | 블록 수 | 토큰 벡터 차원 | attention 헤드 수 | 4칸 패치 연산량 |
|---|---:|---:|---:|---:|
| DiT-S | 12 | 384 | 6 | 1.4 Gflops |
| DiT-B | 12 | 768 | 12 | 5.6 Gflops |
| DiT-L | 24 | 1,024 | 16 | 19.7 Gflops |
| DiT-XL | 28 | 1,152 | 16 | 29.1 Gflops |

12개 모델에는 같은 학습 설정을 적용했다. 최적화에는 AdamW를 썼고 배치당 이미지 256장과 고정 학습률 0.0001을 사용했다. 이미지 증강은 좌우 반전에 한정했으며 평가는 학습 중 가중치를 지수이동평균한 모델로 수행했다. 각 모델을 40만 스텝에서 비교한 값과, 가장 큰 모델을 더 오래 학습해 얻은 최종 벤치마크 값은 서로 다른 실험 결과다.

## 결과

### 같은 스텝에서 비교한 모델 크기와 패치 크기

그림 6은 12개 구성을 두 방향으로 비교한다. 위쪽 그래프에서는 패치 크기를 고정했을 때 더 깊고 넓은 모델이 학습 과정에서 더 낮은 FID를 보인다. 아래쪽 그래프에서는 각 모델의 크기를 고정하고 패치를 줄였을 때도 FID가 낮아진다. 두 번째 비교에서는 파라미터 수가 거의 일정하므로 가중치 개수만으로 품질 차이를 설명하기 어렵다.

그림 8은 같은 실험을 순전파 연산량 기준으로 다시 그린다. 각 점은 40만 스텝 학습한 모델 한 개다. 순전파 연산량과 FID-50K의 상관계수는 −0.93이었다. 예를 들어 작은 모델에 2칸 패치를 쓰는 DiT-S/2와 그보다 큰 모델에 4칸 패치를 쓰는 DiT-B/4는 연산량이 비슷하며 FID도 비슷하다. 이 관계는 논문에서 평가한 모델, 데이터, 학습 조건의 범위에서 관찰됐다.

![[assets/peebles-2023-scalable-diffusion-models-with-transformers/fig08.png]]
*Figure 8: 40만 스텝 학습 후 순전파 연산량과 FID의 상관관계 (Peebles와 Xie, 2023, p.8)*

그림 9에서는 가로축의 의미가 달라진다. 저자들은 순전파 연산량에 배치 크기와 학습 스텝을 곱한 뒤, 역전파 비용까지 반영하려고 그 값의 약 3배를 누적 학습 비용으로 잡았다. 예를 들어 XL/2는 스텝당 비용이 더 크지만 누적 비용이 약 100억 Gflops를 넘으면 같은 누적 비용을 쓴 XL/4보다 FID가 낮았다. 어떤 모델이 주어진 예산에서 유리한지 판단할 때 학습 스텝당 성능과 구별할 지점이다.

### 해상도와 조건 강도에 따른 최종 품질

최종 실험에서는 256×256 모델을 700만 스텝, 512×512 모델을 300만 스텝 학습했다. 512×512 이미지의 latent는 64×64이므로 같은 2칸 패치를 사용해도 토큰이 1,024개다. 따라서 512×512 모델은 순전파에 524.6 Gflops를 사용한다.

Classifier-free guidance는 클래스를 주었을 때와 비웠을 때의 노이즈 예측 차이를 이용한다. 강도를 1보다 높이면 클래스가 예측에 미친 영향을 더 크게 반영한다. 표 2와 표 3의 수치를 함께 보면 FID의 변화와 실제 이미지의 다양성을 포괄하는 정도인 recall의 변화를 동시에 읽을 수 있다.

| 해상도 | guidance 강도 | FID-50K ↓ | Precision ↑ | Recall ↑ |
|---|---|---:|---:|---:|
| 256×256 | 미적용 | 9.62 | 0.67 | 0.67 |
| 256×256 | 1.25 | 3.22 | 0.76 | 0.62 |
| 256×256 | 1.50 | 2.27 | 0.83 | 0.57 |
| 512×512 | 미적용 | 12.03 | 0.75 | 0.64 |
| 512×512 | 1.25 | 4.64 | 0.81 | 0.57 |
| 512×512 | 1.50 | 3.04 | 0.84 | 0.54 |

![[assets/peebles-2023-scalable-diffusion-models-with-transformers/tab02.png]]
*Table 2: ImageNet 256×256에서 모델별 생성 품질과 다양성 (Peebles와 Xie, 2023, p.9)*

256×256에서 DiT의 FID 2.27은 표에 실린 LDM-4-G의 3.60과 StyleGAN-XL의 2.30보다 낮았다. 저자들은 학습량을 235만 스텝으로 줄인 시점에도 DiT-XL/2가 FID 2.55를 기록했다고 보고했다. 같은 모델 안에서 guidance 강도를 높이면 FID와 precision은 개선되지만 recall은 낮아졌다. 특정 지표의 최저점이 모든 기준에서 최선인 설정을 뜻하지 않는 이유다.

512×512에서 DiT의 FID 3.04는 표에 실린 기존 diffusion model의 최저값 3.85를 개선했다. 이 해상도에서는 StyleGAN-XL이 2.41을 기록했으므로 모델 계열에 따라 비교 결론이 달라진다. 또한 표 3은 기존 연구와 조건을 맞추기 위해 실제 이미지 1,000장으로 precision과 recall을 계산했다.

![[assets/peebles-2023-scalable-diffusion-models-with-transformers/tab03.png]]
*Table 3: ImageNet 512×512에서 모델별 생성 품질과 다양성 (Peebles와 Xie, 2023, p.9)*

### 추론 단계 수와 이미지당 연산 예산

그림 10은 학습을 40만 스텝에서 마친 각 모델에 노이즈 제거를 16단계부터 1,000단계까지 적용한 실험이다. 작은 모델을 더 많이 호출하는 선택과 큰 모델을 더 적게 호출하는 선택이 같은 품질로 이어지는지 확인할 수 있다.

| 모델 | 샘플링 단계 | 이미지당 연산량 | FID-10K ↓ |
|---|---:|---:|---:|
| DiT-L/2 | 1,000 | 80.7 Tflops | 25.9 |
| DiT-XL/2 | 128 | 15.2 Tflops | 23.7 |

이 비교에서 큰 모델은 이미지 한 장에 약 5분의 1의 연산을 쓰면서 더 낮은 FID를 기록했다. 학습이 끝난 뒤 반복 횟수를 늘리는 것으로 각 단계의 예측을 담당하는 신경망 크기 차이를 보완하는 데 한계가 있음을 보여준다.

## 한계

논문이 직접 평가한 과제는 ImageNet의 클래스 조건 이미지 생성이다. 텍스트 조건에서는 길이가 다른 단어열을 이미지의 여러 위치와 대응시켜야 하므로, 하나의 클래스와 하나의 확산 시점을 전달할 때 관찰한 조건 주입 방식의 순위를 그대로 적용할 근거는 없다. 저자들은 텍스트 조건 이미지 생성 모델에 DiT를 적용하는 일을 후속 연구로 제시한다.

피지컬 AI 세미나에서 이 연구가 다루는 범위도 같다. 세미나 전반부의 패치는 이미지의 공간 격자를 나눈 단위이고, 후반부 FAST의 토큰은 시간에 따른 로봇 명령을 압축한 단위다. DiT 논문의 FID는 이미지 생성 실험의 지표다. FAST의 압축률과 로봇 과제 성공률은 세미나가 함께 다룬 별도 논문의 결과다.

## 핵심 용어

| 용어 | 뜻 |
|---|---|
| DiT-XL/2 | 블록 28개의 XL 모델에 한 변이 2인 latent 패치를 입력한 구성 |
| adaLN-Zero | 조건별 잔차 배율을 0에서 시작해 처음에 각 블록이 입력을 그대로 전달하는 구조 |
| Gflops | 모델의 순전파 한 번에 필요한 부동소수점 연산 10억 회 단위 |
| FID-50K | 생성 이미지 5만 장과 실제 이미지의 특징 분포가 떨어진 정도 |

## 관련 페이지

- [[physical-ai/dsba-2026-physical-ai-seminar-c03-s02-dit-fast|DSBA 피지컬 AI 세미나 C03-S02, DiT와 FAST]]는 전반부에서 그림 3의 블록 구조와 그림 8의 연산량 실험을 설명한 뒤 표 2, 3의 결과를 guidance 강도별로 비교한다.
- [[llms/peebles-2022-scalable-diffusion-models-with-transformers|DiT arXiv판과 부록]]에서 같은 연구의 디코더 비교와 추가 샘플을 볼 수 있다.
- [[llms/rombach-2022-high-resolution-image-synthesis-with-latent|Latent Diffusion]]은 DiT가 사용한 두 단계 이미지 생성 방법과 U-Net 기반 비교 모델을 설명한다.
