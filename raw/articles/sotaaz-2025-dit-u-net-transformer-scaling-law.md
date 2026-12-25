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
publication_date: "2025-12-02T08:02:17.926Z"
fetched_at: "2026-12-25T15:36:43+0900"
extractor_tier: "jina"
tags: []
---

> 수집 메모 — `scripts/fetch_article.py` 가 사용자의 명시적 URL 지시에 따라 가져왔다 (CLAUDE.md rule #1 의 자료 수집 예외). 추출 tier: `jina`. 본문은 원문 그대로이며 요약·번역·윤문하지 않았다.
> `category` 는 임시값이므로 Step 3 에서 확정할 것.

---

[SOTAAZ Lab](https://sotaaz.com/)

[Blog](https://sotaaz.com/blog)[Paper of the Week](https://sotaaz.com/paper-of-the-week)[Series](https://sotaaz.com/series)[Courses](https://sotaaz.com/courses)[Pricing](https://sotaaz.com/pricing)

[Log in](https://sotaaz.com/auth/signin?callbackUrl=%2Fpost%2Fdit-diffusion-transformers)[Sign up](https://sotaaz.com/auth/signin?callbackUrl=%2Fpost%2Fdit-diffusion-transformers)

Models & Algorithms•[SOTAAZ Lab](https://sotaaz.com/about/ko)•December 2, 2025•[EN](https://sotaaz.com/post/dit-diffusion-transformers-en)

# DiT: U-Net 버리고 Transformer 쓰니까 Scaling Law가 적용됐다 (Sora 기반기술)

U-Net은 크기 키워도 성능 향상이 수확체감. DiT는 모델이 클수록 일관되게 좋아집니다. Sora의 기반이 된 아키텍처 완전 분석.

![Image 1: DiT: U-Net 버리고 Transformer 쓰니까 Scaling Law가 적용됐다 (Sora 기반기술)](https://cdn.sanity.io/images/11k7hfqk/production/ebd262117eb4a22a68e0d43f8bb1c903904c3d26-1776x988.png?rect=10,0,1756,988&w=1200&h=675)

![Image 2: Blog Image](https://cdn.sanity.io/images/11k7hfqk/production/b7b7cfd005cd9c8b5df92069b69afb73dd311404-1252x1014.png)

> **TL;DR**: DiT는 Diffusion 모델의 backbone을 U-Net에서 Vision Transformer로 교체합니다. Scaling law가 적용되어 모델이 커질수록 성능이 일관되게 향상됩니다. Sora의 기반 기술입니다.

### 1. U-Net의 한계[#](https://sotaaz.com/post/dit-diffusion-transformers#1-u-net%EC%9D%98-%ED%95%9C%EA%B3%84)

#### 1.1 왜 U-Net이었나?[#](https://sotaaz.com/post/dit-diffusion-transformers#11-%EC%99%9C-u-net%EC%9D%B4%EC%97%88%EB%82%98)

DDPM부터 Stable Diffusion까지, 모든 주요 Diffusion 모델이 U-Net을 사용한 이유:

1.   **Skip Connections**: 고해상도 정보 보존
2.   **Multi-scale Processing**: 다양한 해상도의 특징 추출
3.   **Proven Architecture**: 세그멘테이션에서 검증됨

#### 1.2 U-Net의 문제점[#](https://sotaaz.com/post/dit-diffusion-transformers#12-u-net%EC%9D%98-%EB%AC%B8%EC%A0%9C%EC%A0%90)

[](https://sotaaz.com/post/dit-diffusion-transformers#paywall)

![Image 3](https://cdn.sanity.io/images/11k7hfqk/production/ebd262117eb4a22a68e0d43f8bb1c903904c3d26-1776x988.png?w=800&fm=jpg)
### 여기부터는 유료 연재입니다

*   ✓ 「디퓨전 모델: DDPM부터 DiT까지」 연재 전체: 한국어 3편, 영어 6편
*   ✓ Jupyter 노트북 3개
*   ✓ 한 번 결제, 기한 없음. 결제한 이메일로 로그인하면 열립니다.

이 연재만 열기$12 · 1회 모든 프리미엄 연재 구독$14.99/월 · 연 $99

연재 단품은 로그인 없이 결제됩니다. 구독은 무료 계정이 필요합니다.

## 이 글의 자료

### Jupyter Notebook

Series pass or subscription to download

$14.99/mo

### Jupyter Notebook

Sign up to download

Sign up free

[다음 편 · 4편 Premium PixArt-α: Stable Diffusion 학습비용 $600K를 $26K로 줄인 방법 분해 학습(Decomposed Training)으로 T2I 학습 효율을 23배 높인 비결. 학술 연구자도 접근 가능한 Text-to-Image 모델 만들기. →](https://sotaaz.com/post/pixart-alpha-text-to-image)

›연재 전체 목차 (6편)
1.   [1 DDPM 수식 완전 정복: Forward/Reverse Process 직접 유도하기](https://sotaaz.com/post/ddpm-diffusion-models)
2.   [2 512×512에서 1024×1024로: Latent Diffusion이 해상도 한계를 깬 방법](https://sotaaz.com/post/latent-diffusion-models)
3.   3 DiT: U-Net 버리고 Transformer 쓰니까 Scaling Law가 적용됐다 (Sora 기반기술)읽는 중 
4.   [4 PixArt-α: Stable Diffusion 학습비용 $600K를 $26K로 줄인 방법 Premium](https://sotaaz.com/post/pixart-alpha-text-to-image)
5.   [5 SANA: O(n²)→O(n) Linear Attention으로 1024² 이미지 0.6초 생성 Premium](https://sotaaz.com/post/sana-linear-attention)
6.   [6 Flow Matching vs DDPM: 왜 ODE가 더 빠르고 직관적인가](https://sotaaz.com/post/flow-matching-vs-ddpm-ko)

Discover more

Learn a Language

Learn to Code

Enroll in Classes

[SOTAAZ Blog](https://sotaaz.com/)
Exploring the frontiers of AI, LLMs, and Diffusion models. Building the future, one line of code at a time.

Learn AI Tools

### Explore

*   [Blog](https://sotaaz.com/blog)
*   [Series](https://sotaaz.com/series)
*   [Pricing](https://sotaaz.com/pricing)
*   [Courses](https://sotaaz.com/courses)

### Work with us

*   [Engineering Services](https://sotaaz.com/services)
*   [Nestoz Inc.](https://nestoz.co/)
*   [Support our GPU bill](https://donate.stripe.com/5kQdR8a2w1WLfF1cWVg7e00)

[](https://www.threads.com/@sotaaz_lab)[](https://x.com/sotaaz_lab)

© 2026 SOTAAZ Lab All rights reserved.
