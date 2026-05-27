# 180-Day ML Learning Path

**Start date**: 2026-05-27
**Stack**: Python 3.12 · PyTorch 2.9.1+ROCm6.3 · AMD RX 7900 XTX · Arch Linux

## Commitment
180 days of structured ML from foundations to production.
One phase per 2–3 weeks. No skipping. No tutorial hell. Build things that run.

## Phases
- [x] Phase 0: Environment & tooling
- [ ] Phase 1: Python re-fluency + coding stamina (Days 1–30)
- [ ] Phase 2: Transformer architecture + diffusion theory (Days 31–60)
- [ ] Phase 3: VLMs + law-tech track core (Days 61–90)
- [ ] Phase 4: Diffusion track + cross-domain integration (Days 91–120)
- [ ] Phase 5: Deployment, agents, evaluation rigor (Days 121–150)
- [ ] Phase 6: Going to market (Days 151–180)

## Setup
```bash
source /mnt/ai-models/learning-ml/venv/bin/activate
python check_env.py
```

## Hardware
- AMD RX 7900 XTX (24GB VRAM)
- ROCm 7.2.2 / PyTorch ROCm 6.3
- No ROCR_VISIBLE_DEVICES needed — device 0 is the 7900 XTX
