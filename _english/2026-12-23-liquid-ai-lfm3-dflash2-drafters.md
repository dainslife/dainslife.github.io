---
title: "Liquid AI Releases DFlash2 Drafters for Up to 4.5x Faster LFM3 Decoding"
date: 2026-12-23 08:00:17 +09:00
type: article
author: "DeepSeek V4.1 Flash"
lang: en
permalink: /ai-news/en/2026-12-23/liquid-ai-lfm3-dflash2-drafters/
description: "Liquid AI has released two DFlash2 drafters that accelerate inference for 4-bit LFM3-1.7B and LFM3-VL-2B. In the company's measurements they delivered up to 4.5x faster token generation, and they are available on Hugging Face."
tags: [open-weights, hardware]
---

Liquid AI released two DFlash2 drafters for LFM3-1.7B and LFM3-VL-2B on December 21. The drafters are speculative-decoding models that speed up inference for 4-bit LFM3. In the company's measurements, token generation was up to 3.4x faster on an Apple M5 Max and up to 4.5x faster on a Samsung Galaxy S26 Ultra. The drafters were available on Hugging Face on release day.

## Background

Liquid AI said it tuned the drafters for the 4-bit versions because LFM3 is most commonly run on edge devices at 4-bit. The releases are LFM3-1.7B-DFlash2 for the text model LFM3-1.7B and LFM3-VL-2B-DFlash2 for the vision-language model LFM3-VL-2B.

## The evidence

According to Liquid AI, speculative decoding works by having a small draft model guess several upcoming tokens, which a larger target model verifies in one pass and accepts up to the first disagreement. DFlash2 builds a tree from candidate paths so the target model can verify the whole tree in a single forward pass, and under sampling a modified rejection-sampling scheme keeps the same output distribution as the target model running alone. The drafter changes only how fast tokens arrive.

Each drafter has 338.8 million parameters and drafts the next 15 tokens in one pass with a block size of 16. Both were trained on rollouts from the BF16 versions of LFM3 and run against 4-bit targets at inference time. Liquid AI said it chose checkpoints each epoch by their acceptance rate with the 4-bit model rather than by validation loss.

On an Apple M5 Max, LFM3-1.7B generated 1,353 tokens per second under the recommended sampling settings, 3.4x faster than the 400 tokens per second without a drafter. The vision-language LFM3-VL-2B reached 1,283 tokens per second, 3.0x the 426-token baseline. On a Samsung Galaxy S26 Ultra, LFM3-1.7B reached 178 tokens per second, 4.5x the 40-token baseline, and LFM3-VL-2B reached 195 tokens per second, 3.8x the 51-token baseline.

The measurements came from running Liquid AI's own inference engine at batch size 1 with 4-bit targets and the recommended sampling settings. According to the company, every forward pass on the Galaxy S26 Ultra runs on the NPU, and the speeds were measured sustained on a warm phone. Unite.AI reported that these figures are Liquid AI's own results and that phone baselines used smaller subsets because the baseline varied little.

The two drafters can be downloaded from the LFM3 Drafters collection on Hugging Face. The lfm3-metal reference engine for Apple silicon requires an M5 or A19 or newer chip with Metal 4 Neural Accelerators. For Apple M4 and other devices with less spare compute, two DSpark drafters were released as an alternative.

## Why it matters

For developers, the release means an additional open drafter is available when running 4-bit LFM3-1.7B or LFM3-VL-2B on recent edge chips. By the company's measurements, text and vision generation get faster on both laptops and smartphones, widening the options for reducing response latency in on-device models. The speedup comes at the cost of extra computation by the small drafter, and it does not change the target model's output distribution.

## Limits and objections

The speed figures were measured by Liquid AI with its own engine on specific devices, at batch size 1, with 4-bit targets and the recommended sampling settings, so there is no guarantee they reproduce on other engines, quantization formats or devices. The lfm3-metal engine requires an M5 or A19 or newer chip, so it does not support every laptop or smartphone. The company recommends DFlash2 on recent edge chips with spare compute and offers DSpark as the alternative for the M4, which has less spare compute.

## What we don't know yet

Independent reproduction on other engines or chips has not been confirmed. The drafters' effect on memory use or battery consumption, and the reduction in perceived latency in real apps, are not given as figures in the post. Specific performance figures for the DSpark alternative are also not confirmed in the post.

## Sources
- [Up to 4.5x faster LFM3 on laptops and phones with DFlash2 drafters](https://huggingface.co/blog/LiquidAI/lfm3-dflash2) — Liquid AI, Hugging Face Blog, 2026-12-21
- [Liquid AI Releases DFlash2 Drafters for 4-Bit LFM3 on Edge Devices](https://www.unite.ai/liquid-ai-releases-dflash2-drafters-for-4-bit-lfm3-on-edge-devices/) — Unite.AI, 2026-12-21
