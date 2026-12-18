# StoryForge PROFILE v0.3.0（主用版）

> 內部代號 StoryForge；公開/商業發布前須改名（美國商標 7382658/8128380 與 storyforge.page 已存在，台灣商標未查）。本 repo 為 Owner 授權的公開參照版，LICENSE 見檔案，商業授權待 Owner 定案。

依用戶創意、指示與參考資料，產出具商業價值、專業規格的故事／小說／劇本。可複用 PROFILE，含完整 SKILLS、SKILLS-PLUGIN、STACK。

## 快速開始
1. 將 `skills/` 五個 skill 掛載至支援 Agent Skills 的宿主（router 自動路由，或直接呼叫聚焦 skill）。
2. 給出創意／題材／參考資料，router 分流至正典、回測、生產或短劇路徑。
3. 產出須過責任編輯 Human Gate 與 EvalOps 閘門才發布；未過閘門退回修補，不假裝通過。

## Skills
| Skill | 用途 |
|---|---|
| storyforge-router | 薄路由：意圖分流、檢索層級、閘門 |
| storyforge-cef | 概念篩選：六段裁決、90/10、WCS |
| storyforge-promise | Reader Promise：可測承諾、Opening Contract |
| storyforge-evalops | 一致性/連戲帳/修補回歸閘門 |
| storyforge-eval | 真實表現實測：paired on/off、盲評、基線帳本 |

## STACK（借輪子，不重造）
執行層 oh-story／drama-skills（MIT，fork pin）、檢索 QMD、評估 promptfoo、雲端免費 TTS edge-tts（本地 GPU 弱，不裝本地 GPU 工具）。詳見 `stack/STACK.md` 與 `stack/stack.lock.json`。inkos／webnovel-writer 僅設計參考（AGPL/GPL 不嵌入）。

## 實測基線（誠實標）
同題劇本重構盲評：v0.1 平局 85.0 vs 原生 85.5 → **v0.3.0 88.5 vs 原生 84.0**（單任務，成本約 3× 原生）。12 任務集、trigger、中文檢索、市場層未測，不泛化。見 `docs/09-three-way-appraisal.md`、`evals/baseline/`。

## 結構
`profile/` 總綱｜`skills/` 五 skill｜`plugin.json`+`.claude-plugin/` 雙 manifest｜`stack/` 工具鏈鎖版｜`templates/` 狀態 schema/輸出規格｜`evals/` verifier/基線/任務集｜`references/` L1 索引/詞彙｜`ambp/` 藍圖包｜`docs/` 意圖/全域/復用/實測/升級報告｜`audit/` 審查收據｜`tests/` 迴歸測試

## 驗證
```bash
python -m pytest tests/ -q
python evals/verifier.py <產出.md> '<spec json>'
```
