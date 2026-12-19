# Profile source map and maintenance

Last reviewed: 2026-12-19. This file supports the public [profile README](../README.md). It is a map of repository-backed descriptions, not an independent certification of each project's performance.

## Featured project sources (6 Pinned Flagships)

| Profile entry | Repository evidence | Claim boundary |
| --- | --- | --- |
| VietLex (V4) | [README](https://github.com/TanNguyen234/VietLex-Tech-Spec/blob/main/README.md), `app/services/`, `app/ingestion/` | Technical evaluation (Golden-50 + 31 real queries + local tests) is documented on V4; independent legal correctness and full production readiness across 518,255 historical records are not claimed. |
| VAIPE-MedGuard | [README](https://github.com/TanNguyen234/vaipe-medguard/blob/main/README.md), `src/`, `notebooks/`, `tests/` | DINOv2 ViT-Base + SubCenter ArcFace + Multi-Exemplar k-NN pipeline with patient-ID grouping; medication image research is not clinical validation or medical advice. |
| MeterRead-VN | [README](https://github.com/TanNguyen234/meterread-vn/blob/main/README.md), `training/`, `mobile/`, `tests/` | Letterboxed ResNet18-UNet + 12-class DualOrientCRNN quantized to 19.7 MB Static QDQ INT8 ONNX (155 ms median CPU, 1.73x faster than FP32); Dryad val ablation 91.68% -> 95.21% EM; 17 pytest + 6 flutter tests passed per README v2.0.0. Field deployment ROI is product framing, not an external utility audit. |
| CV-Review-System | [README](https://github.com/TanNguyen234/CV-Review-System/blob/main/README.md), `backend/`, `Dockerfile` | LangGraph parallel 3-phase evaluators, SSE streaming, hybrid Gemini/Qwen factory, MongoDB Base64 storage, and Dockerized UI; avoid unverified accuracy or throughput claims. |
| antigravity-browser-use | [README](https://github.com/TanNguyen234/antigravity-browser-use/blob/main/README.md), `scripts/`, `skills/`, `rules/` | Real-Chrome CDP wrapper compacting 63 to 21 tools, `semantic_v2` snapshot compaction, tab-scoped Win32 border, and 3-tier `PreToolUse` gate. |
| antigravity-computer-use | [README](https://github.com/TanNguyen234/antigravity-computer-use/blob/main/README.md), `scripts/`, `skills/`, `rules/` | Windows UIA desktop MCP wrapper compacting 63 to 36 tools, QuickJS batching, auto-compiled Win32 border (`csc.exe`), and 3-tier safety gate. |

## Additional public project sources

| Profile entry | Repository evidence | Claim boundary |
| --- | --- | --- |
| finevent-nlp-finance | [README](https://github.com/TanNguyen234/finevent-nlp-finance/blob/main/README.md), `src/`, `app/`, `tests/`, `frontend/` | SEC EDGAR Form 8-K ingestion, 4-class event extraction, character-level span attribution, and 7-tuple revision matching; existence of components does not imply live production uptime guarantees. |
| End-to-End-Fraud-Detection-Pipeline | [README](https://github.com/TanNguyen234/End-to-End-Fraud-Detection-Pipeline/blob/main/README.md), `app/`, `tests/`, `Dockerfile` | FastAPI single & batch (`<=100`) inference API backed by XGBoost on the ULB Credit Card Fraud dataset (284,807 transactions). |
| NEU-Surface-Defect-Detection | [README](https://github.com/TanNguyen234/NEU-Surface-Defect-Detection/blob/main/README.md), `src/`, `analysis/`, `configs/` | CLI-first YOLOv11 training/inference workflow on NEU-DET; do not imply independent factory deployment benchmarks. |
| LLMGateway | [README](https://github.com/TanNguyen234/LLMGateway/blob/main/README.md), `config.yaml`, `docker-compose.yml` | Standalone OMNIGATE proxy built with LiteLLM, Langfuse, and Prometheus. |
| VoxPersona | [README](https://github.com/TanNguyen234/VoxPersona/blob/main/README.md), `src/`, `tools/`, `run.py` | Voice-first persona conversational pipeline and audio tooling. |
| smart-pill-box | [README](https://github.com/TanNguyen234/smart-pill-box/blob/main/README.md), `backend/`, `flutter-app/`, `web-simulator/` | FastAPI backend, Flutter app, and 3D web simulator; hardware simulation does not imply certified medical hardware. |

## Editing rules

1. Confirm each featured repository exists, is Public, and review its current default-branch README and implementation before changing the profile description.
2. Distinguish implemented functionality from proposed work, model evaluation, live integration, and production deployment.
3. Keep the profile in Clean Engineering Hybrid format: valid Markdown headings/tables with controlled HTML (`<details>`, `<picture>`, `<table width="100%">` bento layout, `<kbd>`) and verified telemetry widgets.
4. Use canonical links that open the correct repository. Never reference retired/404 slugs or personal Facebook links.
5. Run `py -3 scripts/validate_profile.py` (or `python scripts/validate_profile.py`) locally before pushing a README edit.
6. Review the GitHub profile page visually after pushing; check desktop/mobile wrapping and every key project link.
7. Keep profile README changes separate from validation/tooling changes in Git history.
