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
publication_date: "2026-02-24T10:32:42.442Z"
fetched_at: "2026-12-25T15:36:43+0900"
extractor_tier: "jina"
tags: []
---

> 수집 메모 — `scripts/fetch_article.py` 가 사용자의 명시적 URL 지시에 따라 가져왔다 (CLAUDE.md rule #1 의 자료 수집 예외). 추출 tier: `jina`. 본문은 원문 그대로이며 요약·번역·윤문하지 않았다.
> `category` 는 임시값이므로 Step 3 에서 확정할 것.

---

[Ultralytics 용어집으로 돌아가기](https://www.ultralytics.com/ko/glossary)
Diffusion Transformer(DiT)는 확산 모델의 U-Net을 잠재 패치에 적용하는 Transformer로 대체한 구조로, SD3, FLUX.1, Sora의 기반 설계입니다.

Diffusion Transformer (DiT)는 컨볼루션 [U-Net](https://www.ultralytics.com/ko/glossary/u-net) 대신 [Transformer](https://www.ultralytics.com/ko/glossary/transformer)를 디노이징 네트워크로 사용하는 [확산 모델](https://www.ultralytics.com/ko/glossary/diffusion-models)입니다. 노이즈가 있는 이미지 잠재 표현을 패치로 나누고, [Vision Transformer (ViT)](https://www.ultralytics.com/ko/glossary/vision-transformer-vit)가 이미지를 처리하는 방식처럼 셀프 어텐션을 사용해 토큰 시퀀스로 처리하며, 각 디노이징 단계에서 제거할 노이즈를 예측합니다. William Peebles와 Saining Xie는 [Scalable Diffusion Models with Transformers](https://arxiv.org/abs/2212.09748)(ICCV 2023)에서 이 모델을 소개했습니다. 여기서 DiT-XL/2는 클래스 조건부 [ImageNet](https://www.ultralytics.com/ko/glossary/imagenet) 256×256에서 [Fréchet Inception Distance (FID)](https://www.ultralytics.com/ko/glossary/frechet-inception-distance-fid) 2.27을 달성해 잠재 확산 모델의 기존 최고 기록인 3.60을 넘어섰습니다. 이 논문은 DiT의 연산량이 증가할수록 이미지 품질이 [꾸준히 향상됨을 보였습니다](https://www.ultralytics.com/ko/glossary/scaling-laws). 이후 Stable Diffusion 3, FLUX.1, OpenAI의 Sora를 비롯한 대부분의 대규모 이미지 및 동영상 생성 모델에서 Transformer 디노이저가 U-Net을 대체했습니다.

## Diffusion Transformer 작동 방식[#](https://www.ultralytics.com/ko/glossary/diffusion-transformer-dit#how-a-diffusion-transformer-works)

DiT는 [Stable Diffusion](https://www.ultralytics.com/ko/glossary/stable-diffusion)에서 사용하는 사전 학습된 [변분 오토인코더](https://www.ultralytics.com/ko/glossary/autoencoder)(VAE)의 [잠재 공간](https://www.ultralytics.com/ko/glossary/latent-space)에서 실행됩니다. VAE의 인코더는 이미지를 8배 다운샘플링하므로 256×256×3 이미지는 32×32×4 잠재 표현이 됩니다. 패치화 계층은 노이즈가 있는 잠재 표현을 p×p 패치로 나누고 각 패치를 토큰으로 선형 임베딩합니다. 패치 크기가 2, 4, 8이면 토큰 수는 각각 256, 64, 16개입니다. 사인-코사인 위치 임베딩은 각 토큰의 원래 위치를 표시하고, Transformer 블록 스택은 시퀀스를 처리하며, 마지막 선형 계층은 각 토큰을 예측된 노이즈와 분산을 나타내는 패치로 변환합니다. 그런 다음 패치를 다시 조립해 잠재 표현의 형태로 만듭니다. 확산 타임스텝과 클래스 레이블 또는 텍스트-이미지 모델의 텍스트 프롬프트가 모든 블록에 조건으로 적용됩니다. 생성 과정에서는 순수한 노이즈에서 시작해 마지막 단계까지 이 예측을 반복하고, VAE 디코더가 깨끗한 잠재 표현을 픽셀로 변환합니다:

논문은 각 블록에 조건을 입력하는 네 가지 방법, 즉 시퀀스에 추가 토큰을 넣는 방법, 교차 어텐션, 적응형 계층 정규화(adaLN), adaLN-Zero를 비교했습니다. adaLN-Zero는 가장 낮은 FID를 달성했으며 연산 효율도 가장 높았습니다. 작은 네트워크는 타임스텝 임베딩과 클래스 임베딩의 합을 읽고, 각 계층 정규화 이후에 적용할 시프트와 스케일, 그리고 각 잔차 분기 출력을 조정하는 게이트를 회귀합니다. 게이트는 0에서 시작하므로 모든 블록은 항등 함수로 학습을 시작합니다. 다음 [PyTorch](https://www.ultralytics.com/ko/glossary/pytorch) 코드에서는 잠재 표현을 패치화하고 한 블록의 어텐션 분기를 적용합니다:

```
import torch
from torch import nn

torch.manual_seed(0)
# A 256x256 image becomes a 4x32x32 latent; 2x2 patches turn it into 256 tokens of width 384 (DiT-S/2)
latent = torch.randn(1, 4, 32, 32)
tokens = nn.Conv2d(4, 384, kernel_size=2, stride=2)(latent).flatten(2).transpose(1, 2)

# adaLN-Zero: the timestep and class embedding regresses a shift, scale, and gate for the attention branch
condition = torch.randn(1, 384)
modulation = nn.Linear(384, 3 * 384)
nn.init.zeros_(modulation.weight)
nn.init.zeros_(modulation.bias)
shift, scale, gate = modulation(condition).unsqueeze(1).chunk(3, dim=-1)

# Self-attention branch of a DiT block, modulated by the condition and scaled by the gate
attention = nn.MultiheadAttention(384, num_heads=6, batch_first=True)
h = nn.functional.layer_norm(tokens, (384,)) * (1 + scale) + shift
out = tokens + gate * attention(h, h, h)[0]
print(f"tokens {tuple(tokens.shape)}, block is identity at initialization: {torch.equal(out, tokens)}")
```

`tokens (1, 256, 384), block is identity at initialization: True`을 출력합니다. 너비가 384인 256개 토큰은 가장 작은 모델인 DiT-S/2와 일치하며, 0 게이트는 학습을 통해 값이 바뀔 때까지 입력을 변경 없이 통과시킵니다. 전체 DiT 블록은 MLP 분기에 사용할 두 번째 시프트, 스케일, 게이트도 회귀합니다.

## 토큰 및 연산량에 따른 확장[#](https://www.ultralytics.com/ko/glossary/diffusion-transformer-dit#scaling-with-tokens-and-compute)

논문에서는 DiT-S(12개 계층, 너비 384)부터 DiT-XL(28개 계층, 너비 1,152)까지 네 가지 크기의 모델을 각각 패치 크기 8, 4, 2로 학습했습니다. 총 12개 모델에서 연산량이 더 깊거나 넓은 네트워크에서 발생했는지 또는 토큰 수 증가에서 발생했는지와 관계없이 FID는 [순전파 연산량(Gflops)](https://www.ultralytics.com/ko/glossary/flops)에 비례했습니다. 패치 크기를 절반으로 줄이면 토큰 수와 연산량은 네 배가 되지만 파라미터는 거의 늘어나지 않습니다. DiT-XL/2는 파라미터 6억 7,500만 개를 가지며, 파라미터 8,400만 개의 VAE는 이 수치에 포함되지 않습니다. 256×256에서는 순전파당 119 Gflops를 사용합니다. 512×512에서는 64×64×4 잠재 표현에서 1,024개 토큰을 처리해 525 Gflops를 사용하고 FID 3.04를 달성합니다. [셀프 어텐션](https://www.ultralytics.com/ko/glossary/self-attention)은 모든 토큰을 서로 비교하므로 해상도가 높아지거나 동영상이 길어지면 비용이 제곱에 비례해 증가합니다. [Ultralytics YOLO26](https://platform.ultralytics.com/ultralytics/yolo26?ul_locale=ko)은 640×640 이미지에서 위치가 400개인 1/32 스케일 단계에만 어텐션을 적용하고 나머지 모든 위치에서는 [컨볼루션](https://www.ultralytics.com/ko/glossary/convolution)을 사용해 [실시간 탐지](https://docs.ultralytics.com/ko/tasks/detect)를 수행함으로써 이 비용을 피합니다.

## DiT와 U-Net 및 ViT 비교[#](https://www.ultralytics.com/ko/glossary/diffusion-transformer-dit#dit-vs-u-net-and-vit)

*   **U-Net 디노이저:** DDPM과 Stable Diffusion 1.x 및 2.x의 U-Net은 여러 해상도에서 작동하는 컨볼루션 인코더-디코더이며, 같은 수준끼리 스킵 연결을 사용하고 낮은 해상도에 어텐션을 추가합니다. DiT는 하나의 토큰 해상도를 유지하고 모든 블록에서 전역 어텐션을 수행하며 이미지에 특화된 설계 선택이 더 적으므로 대규모 언어 모델의 Transformer처럼 확장됩니다.
*   **Vision Transformer:** ViT는 분류와 같은 작업을 위해 이미지를 인코딩합니다. DiT는 ViT의 패치 임베딩과 Transformer 블록을 재사용하고 adaLN-Zero를 통해 타임스텝 조건을 추가하며 각 패치에 대한 예측을 출력합니다.
*   **잠재 확산 및 플로 매칭:**[잠재 확산 모델](https://www.ultralytics.com/ko/glossary/latent-diffusion-model-ldm)은 VAE의 잠재 공간에서 디노이징을 수행하는 전체 프레임워크이며, 확산 또는 [플로 매칭](https://www.ultralytics.com/ko/glossary/flow-matching)은 학습 목표입니다. DiT는 이 프레임워크 안의 디노이징 네트워크이며, 현재 생성 모델은 DiT 백본과 플로 매칭 목표를 결합합니다.

## 텍스트-이미지 및 동영상 DiT[#](https://www.ultralytics.com/ko/glossary/diffusion-transformer-dit#text-to-image-and-video-dits)

*   **[멀티모달 DiT (MMDiT)](https://www.ultralytics.com/ko/glossary/multimodal-ai):** Stable Diffusion 3은 이미지 토큰과 텍스트 토큰에 [모달리티별 가중치를 적용](https://arxiv.org/abs/2403.03206)하고 이를 하나의 어텐션 연산에서 결합하므로 프롬프트와 이미지 간에 양방향으로 정보가 흐릅니다. 이 방식은 타이포그래피와 프롬프트 반영 성능을 향상했으며, Stable Diffusion 3.5 Large는 이 설계를 약 80억 개의 파라미터로 확장합니다.
*   **FLUX.1:** Black Forest Labs의 [FLUX.1](https://huggingface.co/black-forest-labs/FLUX.1-dev)은 [텍스트-이미지](https://www.ultralytics.com/ko/glossary/text-to-image) 생성을 위한 파라미터 120억 개의 정류 플로 Transformer입니다.
*   **[동영상](https://www.ultralytics.com/ko/glossary/text-to-video):** OpenAI의 [Sora 기술 보고서](https://openai.com/index/video-generation-models-as-world-simulators/)는 동영상을 잠재 공간으로 압축하고 시공간 패치로 나누는 확산 Transformer를 설명합니다. 이 방식은 길이, 해상도, 종횡비가 서로 다른 클립을 길이가 다른 토큰 시퀀스로 변환합니다. [동영상 생성](https://www.ultralytics.com/ko/glossary/video-generation)을 위한 Meta의 최대 Movie Gen 모델은 파라미터 300억 개를 가진 Transformer이며, 73,000개의 동영상 토큰으로 구성된 컨텍스트는 초당 16프레임으로 16초 분량의 동영상에 해당합니다.
