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

```vtt
WEBVTT
Kind: captions
Language: ko

00:00:00.880 --> 00:00:03.050
Yes, then I will start the presentation

00:00:03.050 --> 00:00:03.930
Yes, hello

00:00:03.930 --> 00:00:11.210
Hello, I am Shin Hye-joo from the Fundamental team, and today I will be presenting on Scalable Diffusion Models with Transformers (DiT)

00:00:11.210 --> 00:00:14.440
The presentation was made possible with the help of the Fundamental team members

00:00:14.440 --> 00:00:16.170
With the advent of Transformers,

00:00:16.170 --> 00:00:19.890
machine learning is now being led by Transformers

00:00:19.890 --> 00:00:22.010
As many of you may know, in natural language

00:00:22.010 --> 00:00:25.990
processing, vision, and various other domains,

00:00:25.990 --> 00:00:28.060
major neural network architectures

00:00:28.060 --> 00:00:30.400
have been replaced by Transformers

00:00:30.400 --> 00:00:32.150
On the other hand, diffusion models have recently achieved state-of-the-art performance

00:00:32.150 --> 00:00:33.850
in the field of image generation,

00:00:33.850 --> 00:00:35.710
but most still use the U-Net backbone as initially designed

00:00:35.710 --> 00:00:37.600
Since the introduction of the U-Net

00:00:37.600 --> 00:00:39.610
backbone for diffusion models in Denoising Diffusion Probabilistic Models (DDPM),

00:00:39.610 --> 00:00:40.820
various architectural configurations for U-Net,

00:00:40.820 --> 00:00:42.960
such as the use of Adaptive Normalization

00:00:42.960 --> 00:00:50.770
Layers and changes in the number of channels in Convolution

00:00:50.770 --> 00:00:56.790
Layers, have been experimented with; however,

00:00:56.790 --> 00:01:02.240
the high-level structure of the DDPM U-Net backbone remains unchanged

00:01:02.240 --> 00:01:06.530
Due to the characteristics

00:01:06.530 --> 00:01:08.710
of the Convolutional architecture,

00:01:08.710 --> 00:01:12.200
these U-Net backbones have limited scalability

00:01:12.200 --> 00:01:13.300
and face issues with computational efficiency

00:01:13.300 --> 00:01:14.670
Therefore, this paper presents a new type of diffusion model

00:01:14.670 --> 00:01:18.640
based on Transformers, called diffusion

00:01:18.640 --> 00:01:21.120
Transformers, or DiT for short

00:01:21.120 --> 00:01:22.680
Accordingly, it experimentally

00:01:22.680 --> 00:01:25.770
demonstrates the importance of architectural choice

00:01:25.770 --> 00:01:27.240
in diffusion models

00:01:27.240 --> 00:01:28.750
and shows that U-Net-based designs

00:01:28.750 --> 00:01:31.800
are not essential for the performance of diffusion

00:01:31.800 --> 00:01:36.910
models and can be easily replaced with standard designs like Transformers

00:01:36.910 --> 00:01:40.150
The contributions of this paper are as follows:

00:01:40.150 --> 00:01:44.310
we propose DiT, which adheres to the ViT structure

00:01:44.310 --> 00:01:46.140
Specifically, this paper demonstrates the scaling

00:01:46.140 --> 00:01:49.660
law of Transformers in relation to network complexity

00:01:49.660 --> 00:01:52.270
and sample quality

00:01:52.270 --> 00:01:53.540
Furthermore, it clearly shows that by constructing and benchmarking the DiT design space

00:01:53.540 --> 00:02:00.530
within the latent diffusion model (LDMs) framework,

00:02:00.530 --> 00:02:04.290
where the diffusion model is trained in the latent space of VA,

00:02:04.290 --> 00:02:08.720
we can replace the U-Net backbone with a Transformer

00:02:08.720 --> 00:02:10.910
It demonstrates a significant correlation

00:02:10.910 --> 00:02:14.340
between network complexity

00:02:14.340 --> 00:02:17.240
measured in Gflops and sample quality

00:02:17.240 --> 00:02:18.530
measured in FID through experiments,

00:02:18.530 --> 00:02:20.920
showing that DiT is a scalable architecture

00:02:20.920 --> 00:02:23.620
for diffusion

00:02:23.620 --> 00:02:25.450
models. This is related work

00:02:25.450 --> 00:02:27.030
As everyone knows,

00:02:27.030 --> 00:02:28.360
Transformers have replaced

00:02:28.360 --> 00:02:29.980
domain-specific architectures across language,

00:02:29.980 --> 00:02:32.040
vision, reinforcement learning, and meta-learning

00:02:35.000 --> 00:02:35.470
Moreover, it is also used for

00:02:35.470 --> 00:02:40.000
non-spatial data synthesis,

00:02:40.000 --> 00:02:43.780
such as generating CLIP image embeddings in DALL E 2

00:02:43.780 --> 00:02:46.660
Since this topic has been covered extensively in previous presentations,

00:02:46.660 --> 00:02:49.160
I will briefly mention only the necessary parts

00:02:49.160 --> 00:02:52.340
In DiT, similar to the ViT structure, the patchify step,

00:02:52.340 --> 00:02:53.490
which divides the image

00:02:53.490 --> 00:02:55.550
data into patches to input into the attention structure,

00:02:55.550 --> 00:02:56.980
is used as the first layer

00:02:56.980 --> 00:03:01.880
This patchify operation is performed

00:03:01.880 --> 00:03:06.060
after passing through the latent space,

00:03:06.060 --> 00:03:09.440
and I will explain this part in more detail later

00:03:09.440 --> 00:03:12.620
Additionally, regarding the method

00:03:12.620 --> 00:03:14.640
of evaluating architectural complexity,

00:03:14.640 --> 00:03:17.300
it is common in existing image generation papers

00:03:17.300 --> 00:03:20.470
to use the number of parameters when assessing architectural complexity

00:03:20.470 --> 00:03:22.650
However, since the number of parameters generally does

00:03:22.650 --> 00:03:27.290
not take into account the image resolution,

00:03:27.290 --> 00:03:28.430
which significantly affects performance,

00:03:28.430 --> 00:03:30.350
this paper uses the theoretical Gflops perspective

00:03:30.350 --> 00:03:33.510
for analyzing model complexity

00:03:33.510 --> 00:03:38.020
The DDPM diffusion and score-based generative model

00:03:38.020 --> 00:03:39.800
has shown particularly good performance

00:03:39.800 --> 00:03:41.890
as an image generation model,

00:03:41.890 --> 00:03:44.040
often outperforming the previously

00:03:44.040 --> 00:03:46.540
state-of-the-art GAN

00:03:46.540 --> 00:03:49.310
So, before moving on to DiT,

00:03:49.310 --> 00:03:54.740
I will briefly explain a few necessary basic formulas to understand DDPM

00:03:54.740 --> 00:03:56.590
First, regarding the forward process,

00:03:56.590 --> 00:03:58.110
the Gaussian diffusion

00:03:58.110 --> 00:04:00.310
model assumes a forward noise process

00:04:00.310 --> 00:04:03.030
that gradually applies noise

00:04:03.030 --> 00:04:05.520
to the actual data X0

00:04:05.520 --> 00:04:08.410
Accordingly, X0 becomes the following expression

00:04:08.410 --> 00:04:12.600
Here, α-t is a constant hyperparameter

00:04:12.600 --> 00:04:15.390
At this point, using my parameters and track,

00:04:15.390 --> 00:04:17.770
Xt can be sampled as follows

00:04:17.770 --> 00:04:20.820
Here, ε T follows a Gaussian distribution

00:04:20.820 --> 00:04:23.450
with a mean of 0 and a variance of i

00:04:23.450 --> 00:04:25.950
Next is the reverse process,

00:04:25.950 --> 00:04:31.260
where the diffusion model is trained to learn the backward process

00:04:31.260 --> 00:04:34.290
that reverses the damage of the forward process

00:04:34.290 --> 00:04:38.080
At this point, Pθ is structured as follows

00:04:38.080 --> 00:04:39.830
At this time, the diffusion model is used to predict

00:04:39.830 --> 00:04:42.210
the distribution of Pθ

00:04:42.210 --> 00:04:44.820
Here, in the case of qθ,

00:04:44.820 --> 00:04:47.390
it is used to define the correct path

00:04:47.390 --> 00:04:50.850
as the optimal reverse diffusion probability distribution

00:04:50.850 --> 00:04:53.330
used in the training process of the diffusion

00:04:53.330 --> 00:04:55.540
model, and Pθ is the distribution

00:04:55.540 --> 00:04:57.750
we want to predict, as mentioned earlier

00:04:57.750 --> 00:05:01.290
At this time, since both Q* and Pθ are Gaussian,

00:05:01.290 --> 00:05:07.060
DKL can be evaluated using the means and covariances of the two distributions

00:05:07.060 --> 00:05:09.180
In the case of L simple,

00:05:09.180 --> 00:05:11.590
this is a formula for assuming a simple

00:05:11.590 --> 00:05:14.100
fixed value and Gaussian noise

00:05:14.100 --> 00:05:17.270
without directly learning the covariance

00:05:17.270 --> 00:05:21.640
On the other hand, with DKL, we need to learn Lθ in

00:05:21.640 --> 00:05:22.860
a direction that minimizes the error

00:05:22.860 --> 00:05:24.010
by comparing both the mean

00:05:24.010 --> 00:05:25.400
and covariance of q* and Pθ,

00:05:25.400 --> 00:05:28.190
so the noise is learned as L simple,

00:05:28.190 --> 00:05:30.470
and the derived noise

00:05:30.470 --> 00:05:32.660
is used to calculate the mean

00:05:32.660 --> 00:05:34.850
through the DDPM derivation,

00:05:34.850 --> 00:05:36.760
and the predicted mean from L simple

00:05:36.760 --> 00:05:38.420
is used in the Lθ formula,

00:05:38.420 --> 00:05:40.680
allowing the covariance to be learned

00:05:40.680 --> 00:05:44.200
through Lθ

00:05:44.200 --> 00:05:46.730
Next is Classifier Free Guidance

00:05:46.730 --> 00:05:48.740
Classifier Free Guidance is widely known as a technique

00:05:48.740 --> 00:05:50.420
that generates significantly better samples

00:05:50.420 --> 00:05:52.550
than conventional

00:05:52.550 --> 00:05:55.040
sampling methods during the image generation process,

00:05:55.040 --> 00:05:56.880
and this effect can also be observed in the DiT model

00:05:56.880 --> 00:06:01.050
discussed in this paper

00:06:01.050 --> 00:06:03.640
The conDiTional diffusion model takes additional information

00:06:03.640 --> 00:06:07.750
such as the class label c as input

00:06:07.750 --> 00:06:10.080
In this case, the reverse process

00:06:10.080 --> 00:06:13.580
can be represented as follows,

00:06:13.580 --> 00:06:16.120
where ε and the covariance are conditioned

00:06:16.120 --> 00:06:18.560
on C

00:06:18.560 --> 00:06:20.370
At this point, our goal is to increase log (c

00:06:20.370 --> 00:06:25.260
| x) so that the generated image

00:06:25.260 --> 00:06:28.140
better aligns with the condition C

00:06:28.140 --> 00:06:30.240
To do this, by applying Bayes Rule and adding the gradient,

00:06:30.240 --> 00:06:32.850
we can adjust the sampling direction

00:06:32.850 --> 00:06:38.170
using the gradient log

00:06:38.170 --> 00:06:40.630
p(c | x)

00:06:40.630 --> 00:06:45.030
In conclusion, if we know p(c | x),

00:06:45.030 --> 00:06:48.860
Since we can derive p(c | x),

00:06:48.860 --> 00:06:50.770
we can utilize the relationship between the noise prediction network in DDPM

00:06:50.770 --> 00:06:52.930
and the score function to derive such an equation

00:06:52.930 --> 00:06:57.960
in order to guide the sampling process

00:06:57.960 --> 00:07:00.790
in the direction of increasing log p(c | x)

00:07:00.790 --> 00:07:07.230
Here, this s is a scale value

00:07:07.230 --> 00:07:08.330
that adjusts the intensity of guidance

00:07:08.330 --> 00:07:09.760
If S is greater than 1, the guidance becomes stronger,

00:07:09.760 --> 00:07:12.270
reflecting condition C more strongly

00:07:12.270 --> 00:07:14.800
Next is the latent diffusion model

00:07:14.800 --> 00:07:16.460
Training a diffusion model

00:07:16.460 --> 00:07:18.720
directly in high-resolution

00:07:18.720 --> 00:07:21.270
pixel space requires a lot of computational resources

00:07:21.270 --> 00:07:23.230
To solve this, LDM uses an encoder

00:07:23.230 --> 00:07:26.750
like VAE to compress high-resolution images

00:07:26.750 --> 00:07:29.170
into representations in a smaller,

00:07:29.170 --> 00:07:32.500
meaningful latent space, and the diffusion model is trained to predict noise

00:07:32.500 --> 00:07:37.560
in this latent space

00:07:37.560 --> 00:07:39.720
The paper mentions that LDM can achieve good performance

00:07:39.720 --> 00:07:45.470
with fewer Gflops compared to the pixel

00:07:45.470 --> 00:07:47.950
space diffusion model

00:07:47.950 --> 00:07:50.490
ADM, emphasizing compute efficiency

00:07:50.490 --> 00:07:54.260
Specifically, LDM consists of two stages: first,

00:07:54.260 --> 00:07:57.430
it learns an autoencoder

00:07:57.430 --> 00:07:59.070
that uses the trained encoder

00:07:59.070 --> 00:08:01.030
E to learn representations in a smaller space,

00:08:01.030 --> 00:08:03.370
and next, it trains a diffusion model

00:08:03.370 --> 00:08:08.600
where the representation Z is E(x)

00:08:08.600 --> 00:08:11.560
instead of the image X

00:08:11.560 --> 00:08:14.150
At this time, E is used in a frozen state

00:08:14.150 --> 00:08:16.190
Afterward, in the diffusion model,

00:08:16.190 --> 00:08:21.980
z is sampled,

00:08:21.980 --> 00:08:23.680
and the trained decoder x can decode it

00:08:23.680 --> 00:08:27.160
using DZ to generate new images

00:08:27.160 --> 00:08:30.200
Next, I will explain patchify

00:08:30.200 --> 00:08:32.250
As mentioned earlier, the input

00:08:32.250 --> 00:08:33.440
for DiT is Z in

00:08:33.440 --> 00:08:36.720
the latent space

00:08:36.720 --> 00:08:41.350
In this paper, images of size 256 x 256 x 3 are converted to z of shape

00:08:41.350 --> 00:08:46.880
32 x 32 x 4 for input

00:08:46.880 --> 00:08:50.470
The first layer of DiT is patchify,

00:08:50.470 --> 00:08:54.080
which converts each patch of the input into a sequence of t tokens

00:08:54.080 --> 00:08:58.090
by linearly embedding them

00:08:58.090 --> 00:09:02.300
At this point, after patchifying, position embeddings

00:09:02.300 --> 00:09:04.230
based on sine and cosine

00:09:04.230 --> 00:09:07.050
functions are applied to all input tokens, similar to ViT

00:09:07.050 --> 00:09:10.050
The number of tokens T generated by patchify below is determined by p,

00:09:10.050 --> 00:09:14.370
which is the hyperparameter for this patch size

00:09:14.370 --> 00:09:16.520
As you can see in the picture on the left,

00:09:16.520 --> 00:09:17.600
halving p results in T becoming four times larger,

00:09:17.600 --> 00:09:19.380
which means the total number of Transformer

00:09:19.380 --> 00:09:21.990
Gflops increases

00:09:21.990 --> 00:09:23.360
by about four times

00:09:23.360 --> 00:09:27.420
Next, I will explain the design of the DiT block

00:09:27.420 --> 00:09:29.980
After this patchify, the input tokens

00:09:29.980 --> 00:09:33.090
will be fed into this Transformer block

00:09:33.090 --> 00:09:34.970
In addition to this patchified input, values such as noise,

00:09:34.970 --> 00:09:37.190
the time step T,

00:09:37.190 --> 00:09:38.700
and the class label Y

00:09:38.700 --> 00:09:42.220
are used as additional

00:09:42.220 --> 00:09:44.440
condition information

00:09:44.440 --> 00:09:47.480
along with the input to the DiT block

00:09:47.480 --> 00:09:49.960
At this time, the authors designed four blocks

00:09:49.960 --> 00:09:51.880
to compare features

00:09:51.880 --> 00:09:53.160
based on how they apply

00:09:53.160 --> 00:09:54.970
the condition of input tokens

00:09:54.970 --> 00:09:57.550
First is in-context conditioning

00:09:57.550 --> 00:10:05.330
This structure simply treats the vector embeddings of t and c as two additional tokens in the input sequence,

00:10:05.330 --> 00:10:08.750
treating them the same as image tokens

00:10:08.750 --> 00:10:12.280
This is similar to the class token of ViT

00:10:12.280 --> 00:10:14.400
and has the advantage of being able to use the ViT block

00:10:14.400 --> 00:10:18.260
directly without structural modifications

00:10:18.260 --> 00:10:20.020
After passing through the last block,

00:10:20.020 --> 00:10:23.250
the conditioning token is removed from the sequence

00:10:23.250 --> 00:10:27.830
This method also has the advantage of showing similar Gflops to the existing ones

00:10:27.830 --> 00:10:30.870
Next is the second method

00:10:30.870 --> 00:10:32.410
using the cross attention block

00:10:32.410 --> 00:10:36.030
The image token sequence and condition information are separated

00:10:36.030 --> 00:10:37.940
and connected into sequences with an embedding length of 2

00:10:37.940 --> 00:10:40.770
for t and c

00:10:40.770 --> 00:10:42.260
At this point, the Transformer block

00:10:42.260 --> 00:10:44.820
has been modified to include additional

00:10:44.820 --> 00:10:48.060
multi-head cross attention after the multi-head

00:10:48.060 --> 00:10:49.900
self-attention block,

00:10:49.900 --> 00:10:54.800
similar to what was used in LDM for conditioning on class labels

00:10:54.800 --> 00:10:56.650
This type of cross attention

00:10:56.650 --> 00:10:59.050
has the drawback of adding the most Gflops to the model

00:10:59.050 --> 00:11:02.490
while having about a 15% overhead

00:11:02.490 --> 00:11:05.980
Next is this adaptive layer norm

00:11:05.980 --> 00:11:08.270
In the case of this adaptive layer norm,

00:11:08.270 --> 00:11:11.570
it is a design that replaces the standard layer norm

00:11:11.570 --> 00:11:12.900
in the Transformer block

00:11:12.900 --> 00:11:16.550
with Adaptive Layer Norm, as adaptive normalization

00:11:16.550 --> 00:11:22.490
layers are widely used in diffusion models that use GAN or U-Net backbones

00:11:22.490 --> 00:11:27.370
At this point, instead of directly learning the scale

00:11:27.370 --> 00:11:29.560
and shift parameters,

00:11:29.560 --> 00:11:32.070
gamma and beta, for each dimension,

00:11:32.070 --> 00:11:34.620
these values are regressed as the sum of the embedding vectors of T and C

00:11:34.620 --> 00:11:36.240
Compared to other designs, it adds the least Gflops,

00:11:36.240 --> 00:11:38.530
making it the most computationally efficient,

00:11:38.530 --> 00:11:40.960
and it is the only conditioning mechanism

00:11:40.960 --> 00:11:43.640
that is limited

00:11:43.640 --> 00:11:46.130
to applying the same function to all tokens

00:11:46.130 --> 00:11:48.660
Next is the adaLN-Zero block,

00:11:48.660 --> 00:11:52.610
which is a method for regressing the

00:11:52.610 --> 00:11:55.070
dimension-specific scaling parameter α

00:11:55.070 --> 00:11:59.430
used just before the Residual Connection

00:11:59.430 --> 00:12:00.920
for the Adaptive Layer

00:12:00.920 --> 00:12:02.630
Norm mentioned earlier

00:12:02.630 --> 00:12:04.760
It is called zero because the MLP is initialized

00:12:04.760 --> 00:12:07.660
with a zero vector for all α

00:12:07.660 --> 00:12:11.280
This block, like the basic adaLN block,

00:12:11.280 --> 00:12:12.870
adds a small amount of Gflops

00:12:12.870 --> 00:12:16.960
and has advantages in computational efficiency

00:12:16.960 --> 00:12:23.500
The DiT block is designed in four configurations of DiT S, B, and L

00:12:23.500 --> 00:12:25.400
as shown in the table below,

00:12:25.400 --> 00:12:27.340
depending on the number of blocks N and the hidden dimension

00:12:27.340 --> 00:12:32.300
size D, similar to ViT

00:12:32.300 --> 00:12:42.160
These models cover a range of model sizes and flops from 0.3 to 118.6G Gflops,

00:12:42.160 --> 00:12:45.300
allowing for the measurement of performance based on scaling

00:12:45.300 --> 00:12:47.150
After the final DiT block,

00:12:47.150 --> 00:12:48.940
the image token sequence must be decoded into output

00:12:48.940 --> 00:12:50.850
noise predictions and output

00:12:50.850 --> 00:12:54.020
covariance predictions

00:12:54.020 --> 00:12:59.580
All of these outputs have the same shape as the original input space

00:12:59.580 --> 00:13:01.630
This is performed

00:13:01.630 --> 00:13:02.960
using a standard linear decoder,

00:13:02.960 --> 00:13:04.640
and when applying the final layer norm adaLN,

00:13:04.640 --> 00:13:07.440
the final adaptive layer norm

00:13:07.440 --> 00:13:10.510
is applied to linearly decode

00:13:10.510 --> 00:13:16.200
each token into a P x P x 2C tensor

00:13:16.200 --> 00:13:18.370
Here, C is the number of input channels

00:13:18.370 --> 00:13:21.820
in the latent space for DiT

00:13:21.820 --> 00:13:23.760
By rearranging the last decoded

00:13:23.760 --> 00:13:27.120
token into the layout of the original space,

00:13:27.120 --> 00:13:28.200
we can obtain the predicted noise

00:13:28.200 --> 00:13:29.950
and covariance

00:13:29.950 --> 00:13:30.920
In other words, the design space of DiT presented in this paper

00:13:30.920 --> 00:13:35.720
consists of patch size,

00:13:35.720 --> 00:13:37.250
the architecture of the Transformer

00:13:37.250 --> 00:13:39.190
blocks, and the size of the model

00:13:39.190 --> 00:13:42.810
This setup is for exploring the DiT design

00:13:42.810 --> 00:13:44.260
space and experimenting with the scaling

00:13:44.260 --> 00:13:46.970
properties of the model class

00:13:46.970 --> 00:13:52.390
Here, the model is named according to the config and the latent patch size p

00:13:52.390 --> 00:14:02.480
For example, in the case of DiT-XL,

00:14:02.480 --> 00:14:05.460
it means that the XL config is used,

00:14:05.460 --> 00:14:07.850
and when a slash 2 is added later,

00:14:07.850 --> 00:14:09.000
it indicates a model with a patch size of 2

00:14:09.000 --> 00:14:11.370
The training parameters were mostly taken

00:14:11.370 --> 00:14:15.700
from ADM, and

00:14:15.700 --> 00:14:18.730
the specific experimental setup is as follows

00:14:18.730 --> 00:14:24.470
This is the result of comparing the performance of the four block designs

00:14:24.470 --> 00:14:29.070
mentioned earlier for the largest DiT XL2 model in the experiment

00:14:29.070 --> 00:14:35.000
In this case of incontext conDiTioning,

00:14:35.000 --> 00:14:39.500
it has 119.4 Gflops, Cross Attention

00:14:39.500 --> 00:14:41.920
has 137.6 Gflops, and for Adaptive Layer

00:14:41.920 --> 00:14:47.590
Gnome and adaLN-Zero,

00:14:47.590 --> 00:14:48.670
it has 118.6 Gbps

00:14:48.670 --> 00:14:53.590
The image on the bottom left shows the FID results measured during the training process

00:14:53.590 --> 00:14:56.040
In the case of the AadaLN-Zero block,

00:14:56.040 --> 00:15:03.590
it produces a lower FID than the Cross Attention and incontext conDiTioning blocks,

00:15:03.590 --> 00:15:06.620
demonstrating that it is also the most computationally efficient

00:15:06.620 --> 00:15:09.220
At this point, the FiD achieved with the adaLN-Zero model

00:15:09.220 --> 00:15:12.130
at 400K training steps is almost half of that

00:15:12.130 --> 00:15:14.800
of the in-context model,

00:15:14.800 --> 00:15:16.730
which shows that the conditioning mechanism has a decisive impact

00:15:16.730 --> 00:15:21.050
on model quality

00:15:21.050 --> 00:15:23.560
Additionally, the initialization method is also important;

00:15:23.560 --> 00:15:27.520
initializing each DiT block as an identity function,

00:15:27.520 --> 00:15:29.410
that is, initializing with a zero

00:15:29.410 --> 00:15:32.730
vector, shows much better performance

00:15:32.730 --> 00:15:35.280
than the standard adaLN

00:15:35.280 --> 00:15:37.240
Accordingly, in the subsequent

00:15:37.240 --> 00:15:38.730
experiments, I will mention that all DiT models use

00:15:38.730 --> 00:15:40.520
adaLN-Zero for their results

00:15:43.280 --> 00:15:45.440
The image in the bottom right

00:15:45.440 --> 00:15:48.550
shows the results of training 12 DiT models

00:15:48.550 --> 00:15:52.270
by adjusting the model

00:15:52.270 --> 00:15:58.150
configs S, B, L, XL and the patch sizes 8, 4, 2

00:15:58.150 --> 00:16:00.980
We can confirm that DiT-L and

00:16:00.980 --> 00:16:03.600
DiT-XL are relatively similar in terms of Gflops

00:16:03.600 --> 00:16:06.860
compared to other configs

00:16:06.860 --> 00:16:10.290
The purple box below shows the results when only the model config is changed

00:16:10.290 --> 00:16:13.210
while keeping the patch size

00:16:13.210 --> 00:16:16.290
the same, and the blue box shows the results when only the patch size is changed

00:16:16.290 --> 00:16:19.120
while keeping the model config the same

00:16:19.120 --> 00:16:20.320
In all cases, we can confirm that

00:16:20.320 --> 00:16:22.010
increasing the model size

00:16:22.010 --> 00:16:23.900
while decreasing the patch

00:16:23.900 --> 00:16:28.090
size improves the performance of the diffusion model

00:16:28.090 --> 00:16:33.620
The results in the right figure provide insight

00:16:33.620 --> 00:16:35.810
that the number of parameters does not determine the quality of the DiT model

00:16:35.810 --> 00:16:37.970
As the model size remains constant

00:16:37.970 --> 00:16:40.400
and the patch size decreases,

00:16:40.400 --> 00:16:44.270
the total number of parameters in the Transformer

00:16:44.270 --> 00:16:45.470
changes little, with only an increase in Gflops

00:16:45.470 --> 00:16:50.370
These results show that adjusting the model's Gflops

00:16:50.370 --> 00:16:53.500
is indeed key to performance improvement

00:16:53.500 --> 00:16:55.160
To illustrate this further, the graph in the lower left

00:16:55.160 --> 00:16:56.950
shows that different DiTConfigs,

00:16:56.950 --> 00:16:58.640
such as DiT-S/2 and DiT-B/4,

00:16:58.640 --> 00:17:03.610
achieve similar FID values

00:17:03.610 --> 00:17:11.020
when the total Gflops are comparable

00:17:11.020 --> 00:17:21.210
Additionally, the left figure demonstrates a significant negative correlation between model Gflops and FID at 50K,

00:17:21.210 --> 00:17:26.590
indicating that the computational load of the model is a crucial factor in the performance of DiT models

00:17:26.590 --> 00:17:29.660
The graph in the middle shows the FID

00:17:29.660 --> 00:17:32.810
plotted as a function of the total training computation

00:17:32.810 --> 00:17:35.660
for all DiT models

00:17:35.660 --> 00:17:38.780
The training compute is in Gflops for the model

00:17:38.780 --> 00:17:40.330
It can be calculated using the batch size,

00:17:40.330 --> 00:17:43.010
the number of training steps,

00:17:43.010 --> 00:17:47.070
and a factor of 3

00:17:47.070 --> 00:17:48.720
The reason for the factor of 3 here

00:17:48.720 --> 00:17:52.630
is based on the assumption that the backward process

00:17:52.630 --> 00:17:53.630
requires approximately twice

00:17:53.630 --> 00:17:55.960
the computation of the forward process,

00:17:55.960 --> 00:17:57.460
resulting in a total of 3

00:17:57.460 --> 00:17:58.770
This graph shows that even though the smaller DiT model

00:17:58.770 --> 00:18:02.630
trains for a longer time,

00:18:02.630 --> 00:18:07.530
its computing efficiency ultimately decreases

00:18:07.530 --> 00:18:11.480
compared to the larger DiT model that is trained in fewer steps

00:18:11.480 --> 00:18:13.110
The image on the far right

00:18:13.110 --> 00:18:18.450
visually demonstrates the effect of scaling on sample quality

00:18:18.450 --> 00:18:22.390
This confirms that adjusting the model size

00:18:22.390 --> 00:18:26.820
and the number of tokens significantly improves the quality of the images

00:18:26.820 --> 00:18:32.560
The DiT-XL/2 model, structured as shown in the table,

00:18:32.560 --> 00:18:37.630
has achieved SOTA performance

00:18:37.630 --> 00:18:40.900
on the 256X256 and 512X512 ImageNet datasets

00:18:40.900 --> 00:18:46.060
Additionally, when examining

00:18:46.060 --> 00:18:48.460
the impact of model Gflops

00:18:48.460 --> 00:18:51.570
on sample quality,

00:18:51.570 --> 00:18:53.720
we can see the graph

00:18:53.720 --> 00:19:01.030
drawn in the bottom right corner

00:19:01.030 --> 00:19:02.150
Comparing DiT-L2 with 1000 sampling steps to DiT-XL/2

00:19:02.150 --> 00:19:04.480
with 128 steps, we find that

00:19:04.480 --> 00:19:07.550
L/2 uses 80.7 tera flops to sample each image,

00:19:07.550 --> 00:19:08.910
while XL/2 uses significantly less computation

00:19:08.910 --> 00:19:11.730
at 15.2 tera flops,

00:19:11.730 --> 00:19:17.260
which is five times less

00:19:17.260 --> 00:19:18.930
Nevertheless, since XL2 shows better FID,

00:19:18.930 --> 00:19:22.870
we can conclude that

00:19:22.870 --> 00:19:24.770
increasing the computational load

00:19:24.770 --> 00:19:27.210
during the sampling phase

00:19:27.210 --> 00:19:35.610
cannot compensate for a lack of model computation capacity

00:19:35.610 --> 00:19:37.340
While neural network architectures

00:19:37.340 --> 00:19:38.940
are being largely replaced by Transformers

00:19:38.940 --> 00:19:41.660
in natural language

00:19:41.660 --> 00:19:44.230
processing, vision, and various other domains,

00:19:44.230 --> 00:19:46.690
diffusion models have recently achieved state-of-the-art

00:19:46.690 --> 00:19:48.430
performance in image generation,

00:19:48.430 --> 00:19:49.970
but most still use the U-Net backbone

00:19:49.970 --> 00:19:52.810
as originally designed

00:19:52.810 --> 00:19:54.930
This is because the U-Net backbone for diffusion models

00:19:54.930 --> 00:19:58.340
was first introduced in DDPM

00:19:58.340 --> 00:20:01.490
However, due to the limitations of U-Net,

00:20:01.490 --> 00:20:03.360
which has restricted scalability and computational efficiency issues

00:20:03.360 --> 00:20:06.710
because of the characteristics of convolutional architectures,

00:20:06.710 --> 00:20:07.900
this paper presents DiT, a new type of diffusion model

00:20:07.900 --> 00:20:13.450
based on Transformers

00:20:13.450 --> 00:20:16.080
This DiT undergoes a patchify process as the first layer,

00:20:16.080 --> 00:20:17.980
embedding each patch of the input

00:20:17.980 --> 00:20:21.510
linearly to convert the spatial input

00:20:21.510 --> 00:20:25.220
into a token sequence,

00:20:25.220 --> 00:20:28.010
thereby reducing the overall dimension

00:20:28.010 --> 00:20:32.770
Next, in addition to the noisy input image

00:20:32.770 --> 00:20:34.320
after patchify, additional conditional information

00:20:34.320 --> 00:20:38.580
such as noise time step T

00:20:38.580 --> 00:20:41.080
and class label c is also used as input to the DiT block

00:20:41.080 --> 00:20:44.120
We designed four blocks

00:20:44.120 --> 00:20:46.060
based on different methods of applying conditions

00:20:46.060 --> 00:20:48.250
to the input tokens to compare their features

00:20:48.250 --> 00:20:51.270
As a result, since adaLN was efficient

00:20:51.270 --> 00:20:54.700
in terms of both efficiency and accuracy,

00:20:54.700 --> 00:20:56.700
we compared the performance

00:20:56.700 --> 00:21:00.080
using the adaLN-Zero block with SOTA models

00:21:00.080 --> 00:21:02.700
The main insights were that increasing the model size

00:21:02.700 --> 00:21:04.230
and reducing the patch

00:21:04.230 --> 00:21:05.980
size significantly improved the diffusion model

00:21:05.980 --> 00:21:08.960
in all cases, that Gflops

00:21:08.960 --> 00:21:15.440
rather than the number of parameters

00:21:15.440 --> 00:21:18.790
determines the quality of the DiT model results,

00:21:18.790 --> 00:21:22.340
and that smaller DiT models are less computationally efficient

00:21:22.340 --> 00:21:25.190
compared to larger DiT models trained for fewer steps,

00:21:25.190 --> 00:21:28.700
even if trained for a longer time

00:21:28.700 --> 00:21:31.310
Through experiments, we confirmed that

00:21:31.310 --> 00:21:31.960
adjusting both the model size

00:21:31.960 --> 00:21:34.500
and the number of tokens noticeably enhances visual quality

00:21:34.500 --> 00:21:37.440
Finally, the DiT model, composed of this optimal combination,

00:21:37.440 --> 00:21:45.780
showed the lowest FID among all generative models,

00:21:45.780 --> 00:21:49.040
including the StyleGAN XL,

00:21:49.040 --> 00:21:53.160
which boasts previous SOTA performance

00:21:53.160 --> 00:22:00.030
That's all for the presentation

00:22:00.030 --> 00:22:07.820
Thank you for listening

00:22:07.820 --> 00:22:13.810
What does 256X256X3 mean in the Design

00:22:13.810 --> 00:22:20.910
Space of DiT, and what does 32X32X4 mean?

00:22:20.910 --> 00:22:27.000
This part is connected to the patchify section

00:22:27.000 --> 00:22:30.460
and the LDM part

00:22:30.460 --> 00:22:34.030
256X256X3 is the original size

00:22:34.030 --> 00:22:36.720
of the training dataset

00:22:36.720 --> 00:22:40.480
that we input at the beginning

00:22:40.480 --> 00:22:44.510
However, if we use the image

00:22:44.510 --> 00:22:49.760
with a resolution of 256X256X3 as it is,

00:22:49.760 --> 00:22:53.670
there are computational disadvantages

00:22:53.670 --> 00:22:57.270
in terms of efficiency

00:22:57.270 --> 00:22:59.530
for this high-resolution pixel space

00:22:59.530 --> 00:23:02.440
Therefore, the idea is to compress it

00:23:02.440 --> 00:23:06.350
into a new representation

00:23:06.350 --> 00:23:09.830
Z in a latent space composed of 32X32X4 and use this as input

00:23:09.830 --> 00:23:20.240
Thus, dividing 256X256X3 by this number

00:23:20.240 --> 00:23:23.670
gives us 48,

00:23:23.670 --> 00:23:28.370
which means there is an advantage in that

00:23:28.370 --> 00:23:31.040
we can confirm the same performance with a size

00:23:31.040 --> 00:23:32.140
that is 48 times smaller

00:23:32.140 --> 00:23:35.970
So, if we look at the number 3,

00:23:35.970 --> 00:23:37.750
it seems to represent each channel of RGB;

00:23:37.750 --> 00:23:38.490
can we interpret it that way?

00:23:38.490 --> 00:23:39.350
Yes, that's right

00:23:39.350 --> 00:23:42.270
If we say it's a black and white image,

00:23:42.270 --> 00:23:45.480
the number 3 can change to 1, and yes,

00:23:45.480 --> 00:23:46.190
that's right

00:23:46.190 --> 00:23:49.200
Then if we use 8 bits,

00:23:49.200 --> 00:23:51.380
it can be 2 to the power of 8,

00:23:51.380 --> 00:23:53.760
and if we use 4 bits,

00:23:53.760 --> 00:23:57.170
it can be 2 to the power of 4, right? Yes

00:23:57.170 --> 00:24:00.320
Then, when we understand, we can represent all images with 256X256X2

00:24:00.320 --> 00:24:07.010
to the power of 4

00:24:07.010 --> 00:24:09.140
Is this how we can understand it?

00:24:09.140 --> 00:24:15.540
Is it correct to say 256X256X2 to the power of 4 at the end?

00:24:15.540 --> 00:24:18.150
So the meaning of 3 is the RGB

00:24:18.150 --> 00:24:20.720
3 channels, right?

00:24:20.720 --> 00:24:23.930
If you look at it in black and white,

00:24:23.930 --> 00:24:24.880
it can be considered as one channel,

00:24:24.880 --> 00:24:26.280
so you could say it's 1

00:24:26.280 --> 00:24:29.500
But this black and white 1,

00:24:29.500 --> 00:24:32.760
if we just talk about pixels,

00:24:32.760 --> 00:24:35.890
means that if this pixel is composed of 8 bits,

00:24:35.890 --> 00:24:36.980
then 2 to the power of 8

00:24:36.980 --> 00:24:40.400
gives us 256 different combinations

00:24:40.400 --> 00:24:45.250
But if we consider it as a 4-bit image,

00:24:45.250 --> 00:24:47.460
since 2 to the power of 8 is too much,

00:24:47.460 --> 00:24:51.300
we can say that it can be divided into 16 levels from black

00:24:51.300 --> 00:24:53.740
to white using gray

00:24:53.740 --> 00:24:59.350
Then, since it's 256 x 256 x 2 to the power of 4,

00:24:59.350 --> 00:25:04.310
it would ultimately be 16

00:25:04.310 --> 00:25:05.760
Can we say that the number of possible cases for all images that can be input

00:25:05.760 --> 00:25:11.480
is 256 x 256 x 16?

00:25:11.480 --> 00:25:18.480
In fact, I wasn't too unfamiliar with 3 because in typical image processing,

00:25:18.480 --> 00:25:20.810
RGB values are recognized as separate dimensions,

00:25:20.810 --> 00:25:28.050
so I followed along to the point

00:25:28.050 --> 00:25:34.070
where each dimension corresponds to the RGB values

00:25:34.070 --> 00:25:36.880
Transitioning to the bit side

00:25:36.880 --> 00:25:39.250
seems to be a deeper

00:25:39.250 --> 00:25:42.620
consideration from a computer's perspective,

00:25:42.620 --> 00:25:45.880
which is something I haven't thought about

00:25:45.880 --> 00:25:49.600
Because yes, that's right, the wide width is 256X256,

00:25:49.600 --> 00:25:53.330
and that becomes the number of channels

00:25:53.330 --> 00:25:58.170
for the R channel,

00:25:58.170 --> 00:26:00.320
G channel, and B channel,

00:26:00.320 --> 00:26:02.020
which are three separate channels

00:26:02.020 --> 00:26:04.460
If we classify this

00:26:04.460 --> 00:26:07.160
with all the possible cases

00:26:07.160 --> 00:26:08.870
we can have,

00:26:08.870 --> 00:26:11.510
or if there are all

00:26:11.510 --> 00:26:13.640
the possible cases,

00:26:13.640 --> 00:26:15.850
we can know

00:26:15.850 --> 00:26:17.480
how many pictures we can create

00:26:17.480 --> 00:26:20.310
with this 256 by 256, right?

00:26:20.310 --> 00:26:23.050
But from the perspective of this data,

00:26:23.050 --> 00:26:25.650
how many possible cases can the data

00:26:25.650 --> 00:26:29.140
we have

00:26:29.140 --> 00:26:31.870
and use in our dimension have?

00:26:31.870 --> 00:26:33.960
However, if each of these

00:26:33.960 --> 00:26:38.210
possible cases

00:26:38.210 --> 00:26:43.100
has some meaning,

00:26:43.100 --> 00:26:45.000
how should we relate them

00:26:45.000 --> 00:26:47.310
if we complain about this semantically?

00:26:47.310 --> 00:26:48.350
It's a process of figuring out

00:26:48.350 --> 00:26:51.380
how to set everything up

00:26:51.380 --> 00:26:52.860
so that we can achieve the results we want

00:26:52.860 --> 00:26:59.360
So, reducing it to 32 x 32

00:26:59.360 --> 00:27:03.170
x 4 means we've reduced it by 48 times,

00:27:03.170 --> 00:27:06.390
and looking at 32 and 32 in terms of width

00:27:06.390 --> 00:27:08.460
and height means we've done 8 times downsampling

00:27:08.460 --> 00:27:11.120
But we don't know what the 4 means when moving from 3 to 4

00:27:11.120 --> 00:27:12.420
So, if we understand what the 4 represents,

00:27:12.420 --> 00:27:14.650
we can know the ratio between all the input information

00:27:14.650 --> 00:27:21.070
and the output information,

00:27:21.070 --> 00:27:22.030
and we can make some guesses

00:27:22.030 --> 00:27:28.260
So if 3 represents the RGB 3 channels of pixel data,

00:27:28.260 --> 00:27:31.320
and each channel is 8 bits, then it results in an information count of over a terabyte,

00:27:31.320 --> 00:27:39.500
which is 12 to the power of something

00:27:39.500 --> 00:27:43.110
However, if we consider that

00:27:43.110 --> 00:27:46.600
humans can recognize to some extent

00:27:46.600 --> 00:27:48.290
even in black and white,

00:27:48.290 --> 00:27:49.810
and if we want to analyze or achieve

00:27:49.810 --> 00:27:51.960
a certain purpose with an image,

00:27:51.960 --> 00:27:53.630
we can reduce the 3 channels to 1 channel

00:27:53.630 --> 00:27:55.530
Even if we think of it as 16 levels of gray

00:27:55.530 --> 00:28:00.130
instead of 256 levels,

00:28:00.130 --> 00:28:03.120
the total number of all possible inputs would be 256

00:28:03.120 --> 00:28:10.710
x 256 x 16

00:28:10.710 --> 00:28:11.530
Then, whether we apply some function

00:28:11.530 --> 00:28:14.680
or algorithm like diffusion, ultimately,

00:28:14.680 --> 00:28:19.650
we need to go through a process

00:28:19.650 --> 00:28:20.830
to create the desired result,

00:28:20.830 --> 00:28:24.010
whether it's creating a new image

00:28:24.010 --> 00:28:25.260
or whatever

00:28:25.260 --> 00:28:27.360
So, if we look at it in the same dimension,

00:28:27.360 --> 00:28:29.030
the image of 256 x

00:28:29.030 --> 00:28:30.150
256 x 16 will eventually have a correlation

00:28:30.150 --> 00:28:32.860
with another image,

00:28:32.860 --> 00:28:36.840
but the total number created

00:28:36.840 --> 00:28:41.270
is the same, right?

00:28:41.270 --> 00:28:44.510
That's the maximum understanding

00:28:44.510 --> 00:28:47.250
we can have

00:28:47.250 --> 00:28:50.540
Overall, I feel like

00:28:50.540 --> 00:28:54.060
I might have missed this part

00:28:54.060 --> 00:28:58.580
in the process of changing to 16,

00:28:58.580 --> 00:29:00.820
but when we input an image

00:29:00.820 --> 00:29:03.570
and output another image,

00:29:03.570 --> 00:29:05.490
or input an image and extract a word,

00:29:05.490 --> 00:29:08.240
we are essentially extracting

00:29:08.240 --> 00:29:09.980
new information

00:29:09.980 --> 00:29:12.140
Then, if we

00:29:12.140 --> 00:29:13.660
consider the number of all

00:29:13.660 --> 00:29:17.670
the pieces of information we input,

00:29:17.670 --> 00:29:19.820
if 3 represents RGB, and each RGB

00:29:19.820 --> 00:29:21.040
is typically 8

00:29:21.040 --> 00:29:22.660
bits on a computer monitor,

00:29:22.660 --> 00:29:24.710
the amount of information

00:29:24.710 --> 00:29:29.630
would exceed terabytes

00:29:29.630 --> 00:29:31.530
When we say we want to reduce the information

00:29:31.530 --> 00:29:33.320
to a meaningful level,

00:29:33.320 --> 00:29:38.800
if we decide that color is not necessary,

00:29:38.800 --> 00:29:40.220
we can convert it to black and white

00:29:40.220 --> 00:29:41.290
So, when 3 changes to 1, and if 1 is actually 8 bits,

00:29:41.290 --> 00:29:42.560
then the number of information that one

00:29:42.560 --> 00:29:43.420
pixel can hold

00:29:43.420 --> 00:29:46.220
can be seen as 256

00:29:46.220 --> 00:29:52.320
However, even if that

00:29:52.320 --> 00:29:54.900
256 pieces of information

00:29:54.900 --> 00:30:01.620
are not subdivided into 256 levels,

00:30:01.620 --> 00:30:04.250
if we only use 4 bits,

00:30:04.250 --> 00:30:06.430
it would be reduced to 16 levels

00:30:06.430 --> 00:30:09.290
That's why I mentioned 16

00:30:09.290 --> 00:30:11.680
Therefore, the total number of images we can

00:30:11.680 --> 00:30:15.290
input is 256X256X16

00:30:15.290 --> 00:30:19.030
I think I can understand it this way,

00:30:19.030 --> 00:30:20.820
and that's because when we do image processing,

00:30:20.820 --> 00:30:22.800
we convert everything to the YCC

00:30:22.800 --> 00:30:27.220
domain perceptually

00:30:27.220 --> 00:30:30.400
rather than using the RGB channels

00:30:30.400 --> 00:30:32.270
And in the past, when there were no color TVs

00:30:32.270 --> 00:30:33.200
and only black-and-white TVs, we used

00:30:33.200 --> 00:30:36.780
grayscale, and monitors

00:30:36.780 --> 00:30:37.670
were also in grayscale,

00:30:37.670 --> 00:30:39.390
but that was still sufficient for everything

00:30:39.390 --> 00:30:49.150
So when we moved to 32 x 32 x 4,

00:30:49.150 --> 00:30:56.720
if we think of 32 x 32 as going from 256 to 32,

00:30:56.720 --> 00:30:59.830
it means we did downsampling,

00:30:59.830 --> 00:31:01.070
which is equivalent to 2 raised to the power of 3, since 8 is 2

00:31:01.070 --> 00:31:03.270
to the power of 3

00:31:03.270 --> 00:31:05.250
So that means you downsampled

00:31:05.250 --> 00:31:07.350
8 pixels to 1 pixel,

00:31:07.350 --> 00:31:09.470
and if you understand that this represents 4,

00:31:09.470 --> 00:31:12.930
you can know what kind of data

00:31:12.930 --> 00:31:14.020
it has changed into

00:31:14.020 --> 00:31:15.790
Therefore, if color information

00:31:15.790 --> 00:31:17.080
is needed,

00:31:17.080 --> 00:31:19.800
it changes to 3, 2, 1,

00:31:19.800 --> 00:31:22.270
and if that 1

00:31:22.270 --> 00:31:23.800
actually has 8 bits of information,

00:31:23.800 --> 00:31:26.250
the image would have 256 variations

00:31:26.250 --> 00:31:30.220
Even if there aren't 256,

00:31:30.220 --> 00:31:32.230
if we only need half of the information,

00:31:32.230 --> 00:31:35.020
there would be 128 variations

00:31:35.020 --> 00:31:38.970
This is our gray pattern,

00:31:38.970 --> 00:31:41.590
and even if there are only 16 levels of gray,

00:31:41.590 --> 00:31:43.640
we could still perform the desired tasks

00:31:43.640 --> 00:31:48.020
So, 3 actually changes to the number 16

00:31:48.020 --> 00:31:51.870
I think it took me a long time to understand

00:31:51.870 --> 00:31:53.020
because I had never really thought

00:31:53.020 --> 00:31:54.830
about the bit count before

00:31:54.830 --> 00:31:55.890
However, as you mentioned,

00:31:55.890 --> 00:31:58.540
even if we convert this part into bit count,

00:31:58.540 --> 00:32:01.340
we could represent images with 256

00:32:01.340 --> 00:32:03.970
X 256 X bits

00:32:03.970 --> 00:32:06.900
or 3 scales

00:32:06.900 --> 00:32:09.380
However, what I was thinking is that 256X256

00:32:09.380 --> 00:32:12.920
doesn't always have significant meaning

00:32:12.920 --> 00:32:17.030
There are cases where we use image sizes of 224X224

00:32:17.030 --> 00:32:23.580
As the team leader pointed out

00:32:23.580 --> 00:32:27.510
earlier, whether 256X256 just matches

00:32:27.510 --> 00:32:31.460
height and width, this is simply the size of the image

00:32:31.460 --> 00:32:32.920
Therefore, if desired, we could represent all images or videos

00:32:32.920 --> 00:32:37.210
we want with something like 224 X 224 X whatever

00:32:37.210 --> 00:32:39.840
And here, the meaning of 4 channels is likely

00:32:39.840 --> 00:32:44.950
derived from the values in this paper called LDM

00:32:44.950 --> 00:32:47.410
I haven't looked into this meaning,

00:32:47.410 --> 00:32:51.910
but I understand it as mapping to some

00:32:51.910 --> 00:32:55.040
new hypothetical space called latent space,

00:32:55.040 --> 00:32:57.080
just ensuring that it has a value

00:32:57.080 --> 00:33:00.050
smaller than this

00:33:00.050 --> 00:33:01.580
I don't think

00:33:01.580 --> 00:33:03.810
I've really considered the meaning of 4

00:33:03.810 --> 00:33:12.980
But I think you shared a good idea,

00:33:12.980 --> 00:33:15.070
and based on that content,

00:33:15.070 --> 00:33:20.480
I will look into it

00:33:20.480 --> 00:33:24.000
and see if I can share it with you

00:33:24.000 --> 00:33:27.950
So, instead of viewing this as an image,

00:33:27.950 --> 00:33:30.180
let's look at it as numbers

00:33:30.180 --> 00:33:34.150
and consider how many pieces of information

00:33:34.150 --> 00:33:36.180
we have

00:33:36.180 --> 00:33:37.370
The task we want to accomplish is this kind of task,

00:33:37.370 --> 00:33:38.380
and the actual number of valid

00:33:38.380 --> 00:33:45.360
pieces of information for that task

00:33:45.360 --> 00:33:48.530
would be around this amount

00:33:48.530 --> 00:33:51.340
But from an image perspective,

00:33:51.340 --> 00:33:53.550
this was done by applying

00:33:53.550 --> 00:33:56.320
sub-sampling

00:33:56.320 --> 00:33:59.540
That means it was done with a focus on 32 by 32

00:33:59.540 --> 00:34:00.760
However, if we give some significance to the number 4,

00:34:00.760 --> 00:34:17.630
we can gain a better understanding of the data we want to process

00:34:17.630 --> 00:34:22.210
Earlier, since 4 is 2 raised to the power of 2,

00:34:22.210 --> 00:34:26.440
If we consider that a black-and-white image

00:34:26.440 --> 00:34:31.570
was done in only 2 bits, it results in 4

00:34:31.570 --> 00:34:42.960
The information we want is represented as 32 x 32 x 4,

00:34:42.960 --> 00:34:44.190
which is insufficient for handling

00:34:44.190 --> 00:34:47.130
or producing the final information

00:34:47.130 --> 00:34:51.170
Therefore, more information would be needed

00:34:51.170 --> 00:34:52.720
If we assume that

00:34:52.720 --> 00:34:54.640
what we want can process that amount of information,

00:34:54.640 --> 00:34:56.100
and if the algorithm can achieve the desired performance

00:34:56.100 --> 00:35:04.360
in the worst case,

00:35:04.360 --> 00:35:05.720
then it can be done like that

00:35:05.720 --> 00:35:10.320
So, before going into very detailed formulas,

00:35:10.320 --> 00:35:12.380
from a broader perspective,

00:35:12.380 --> 00:35:16.640
it's understandable to think that way,

00:35:16.640 --> 00:35:20.690
but since we don't really know

00:35:20.690 --> 00:35:24.220
who created the algorithm itself

00:35:24.220 --> 00:35:28.310
Just now, the team leader

00:35:28.310 --> 00:35:32.220
mentioned that the reason for 32X32X4 is not

00:35:32.220 --> 00:35:37.790
because it has significant meaning,

00:35:37.790 --> 00:35:38.930
but rather seems to be something

00:35:38.930 --> 00:35:40.870
that was experimentally discovered heuristically

00:35:40.870 --> 00:35:43.320
I will check it once more and provide a response

00:35:43.320 --> 00:35:44.440
As you mentioned, if this is insufficient,

00:35:44.440 --> 00:35:47.170
it might be necessary

00:35:47.170 --> 00:35:49.550
to heuristically change it to 8,

00:35:49.550 --> 00:35:52.660
or as you suggested

00:35:52.660 --> 00:35:59.870
earlier, to change it to 128, 128

00:35:59.870 --> 00:36:02.260
However, here it seems that this was used

00:36:02.260 --> 00:36:04.340
because it was used

00:36:04.340 --> 00:36:05.830
in the existing paper,

00:36:05.830 --> 00:36:07.000
specifically in the VA paper

00:36:07.000 --> 00:36:09.050
I am very grateful for

00:36:09.050 --> 00:36:09.940
the team leader's response,

00:36:09.940 --> 00:36:13.220
and I will share it after confirming

00:36:13.220 --> 00:36:17.340
Yes, but if you look at what those SOC TV

00:36:17.340 --> 00:36:20.650
SOC companies actually produce,

00:36:20.650 --> 00:36:28.050
whether it's FHD, 2K, or 4K,

00:36:28.050 --> 00:36:31.250
they all do sub-sampling at 256x256

00:36:31.250 --> 00:36:39.140
and then run machine learning

00:36:39.140 --> 00:36:42.570
Yes, that's correct

00:36:42.570 --> 00:36:50.120
Hello, rather than having an additional question,

00:36:50.120 --> 00:36:51.700
it seems

00:36:51.700 --> 00:36:55.060
like you are talking about whether 32 x 32 x 4

00:36:55.060 --> 00:36:57.220
can accommodate all the information of a 256 x

00:36:57.220 --> 00:37:01.420
256 x 3 image,

00:37:01.420 --> 00:37:03.890
and for that, the image itself was

00:37:03.890 --> 00:37:08.220
based on ImageNet data, right?

00:37:08.220 --> 00:37:09.900
If the data coming from there

00:37:09.900 --> 00:37:15.500
undergoes an elliptical transformation to 32X32X4,

00:37:15.500 --> 00:37:20.120
the information of the training images is transmitted as it is

00:37:20.120 --> 00:37:27.910
Therefore, the meaning of 4-channel 32X32X4 might have been

00:37:27.910 --> 00:37:30.380
determined somewhat heuristically

00:37:30.380 --> 00:37:32.960
However, I wanted to point out

00:37:32.960 --> 00:37:36.010
that the concept of simple downsampling,

00:37:36.010 --> 00:37:38.500
meaning transforming the image size and causing information loss,

00:37:38.500 --> 00:37:40.180
may not necessarily apply here

00:37:40.180 --> 00:37:43.340
I raised my hand to mention this,

00:37:43.340 --> 00:37:49.140
and it seems we couldn't confirm how

00:37:49.140 --> 00:37:51.140
that part is organized in this presentation

00:37:51.140 --> 00:37:53.920
I will check further and consider organizing it

00:37:53.920 --> 00:37:56.200
to share in the chat room

00:37:56.200 --> 00:37:57.540
where the attendees are present

00:37:57.540 --> 00:37:59.980
Yes, I understand

00:37:59.980 --> 00:38:03.250
Yes, thank you for attending the presentation
```
