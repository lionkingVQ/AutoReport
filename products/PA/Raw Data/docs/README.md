# Panji — Documentation

Bản đồ tài liệu dự án. **Reorg 2026-08-17**: từ listing phẳng → chia nhóm có hệ thống.
Chuẩn tài liệu: [standards/DOC_STANDARD.md](standards/DOC_STANDARD.md). Index feature⇄build⇄doc: [product/FEATURES_INDEX.md](product/FEATURES_INDEX.md).

## Cấu trúc

| Thư mục | Nội dung | Vào nhanh |
|---|---|---|
| **standards/** | Chuẩn viết doc | [DOC_STANDARD.md](standards/DOC_STANDARD.md) |
| **product/** | Roadmap, index feature, funnel | [ROADMAP.md](product/ROADMAP.md) · [FEATURES_INDEX.md](product/FEATURES_INDEX.md) · [ROADMAP_PUBLIC.md](product/ROADMAP_PUBLIC.md) · [MAIN_FUNNELS.md](product/MAIN_FUNNELS.md) · [FEATURE_FLOW_v2.md](product/FEATURE_FLOW_v2.md) |
| **product/research/** | Nghiên cứu | [RESEARCH_User_Personas_JP_TW.md](product/research/RESEARCH_User_Personas_JP_TW.md) · [RESEARCH_Deep_Learning_Modules.md](product/research/RESEARCH_Deep_Learning_Modules.md) |
| **prd/** | Spec tính năng (PRD) | [thư mục prd/](prd/) — 18 PRD |
| **design/** | Design system + UX | [DESIGN_SYSTEM.md](design/DESIGN_SYSTEM.md) · [DESIGN_v3.1_Dark_Mode.md](design/DESIGN_v3.1_Dark_Mode.md) · [UX_AUDIT_2026-07.md](design/UX_AUDIT_2026-07.md) |
| **engineering/** | API contract + analytics | [TRANSLATION_API.md](engineering/TRANSLATION_API.md) · [ANALYTICS_EVENTS.md](engineering/ANALYTICS_EVENTS.md) |
| **engineering/setup/** | Infra setup | [BIGQUERY](engineering/setup/BIGQUERY_LINK_CHECKLIST.md) · [CRASHLYTICS](engineering/setup/CRASHLYTICS_SETUP.md) · [FIRESTORE](engineering/setup/FIRESTORE_FEEDBACK_SETUP.md) |
| **release/** | Store & phát hành | [STORE_LISTING.md](release/STORE_LISTING.md) · [GOOGLE_PLAY_RELEASE.md](release/GOOGLE_PLAY_RELEASE.md) · [RESUBMIT](release/RESUBMIT_TEST_CHECKLIST.md) · APPSTORE_* |
| **release/legal/** | Privacy / Terms | [legal/](release/legal/) |
| **features/** | Dossier hồi tố (feature đã ship) | [features/](features/) |
| **vendor/** | Contract bên thứ 3 | ⚠️ chứa token eUp — **KHÔNG commit** (untracked) |
| **review_reports/** | Output review store | gitignored |

## PRD đang mở (hướng JP/TW + depth)

| PRD | Trạng thái |
|---|---|
| [prd/PRD_Polysemy_Sense_Context.md](prd/PRD_Polysemy_Sense_Context.md) | KHÔNG gated — v2.5b |
| [prd/PRD_Kanji_Delta.md](prd/PRD_Kanji_Delta.md) | Tier A không gated · Tier B gated (Blocker F) |
| [prd/PRD_JA_ZH_Translation.md](prd/PRD_JA_ZH_Translation.md) | Gated (Blocker F) — eUp đã verify hỗ trợ ja↔zh + phồn/giản |

## Handoff giữa các AI session
File ở **root repo** (không nằm trong docs/): `../AGENTS.md` (log ship + handoff Claude↔Grok), `../CLAUDE.md` (rules), `../CHANGELOG.md`.
