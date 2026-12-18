# StoryForge PROFILE（內部代號，v0.1.0）

可複用的故事／小說／劇本生產 PROFILE：依用戶創意、指示、需求與參考資料，經 CEF 內容胚胎篩選、Reader Promise 承諾檢查、EvalOps 評估閘門，產出具商業價值、專業規格的故事、小說、劇本。治理先行、fail-closed、作者保有最終控制權。

## 快速開始
1. 將 `skills/` 下四個 skill 掛載至支援 Agent Skills 的宿主（router 自動路由，或直接呼叫聚焦 skill）。
2. 給出創意／題材／參考資料，router 分流至正典、回測、生產或短劇路徑。
3. 產出須過責任編輯 Human Gate 與 EvalOps 閘門才發布；未過閘門退回修補，不假裝通過。
執行層預計借用 oh-story／drama-skills（MIT，整合時 fork pin 版，尚未整合；未裝執行層時以宿主原生產文+本 profile 閘門 fallback），檢索 QMD，評估 promptfoo；見 `stack/STACK.md`。

## 結構
- `skills/` router＋skill-cef＋skill-promise-structure＋skill-evalops
- `profile/` PROFILE 組裝定義；`stack/` 外部整合清單；`templates/` 產出模板
- `ambp/` PA-ASES 藍圖四 PACK＋dag.tsv；`docs/` 意圖／全域／復用三份研究報告
- `plugin.json`＋`.claude-plugin/plugin.json` 雙 manifest 打包；`tests/`、`evals/` 驗證；`audit/` 審查收據

## 邊界與警示
- **商標**：StoryForge 為內部代號，美國已有同名商標註冊（7382658、8128380）且有同名付費產品；公開／商業發布前必須改名並做台灣＋美國商標檢索。
- profile 是組裝層，非自造 runtime 平台；能力成熟度最高 L2，指標效度待回測證明，不宣稱已驗證。
- AGPL/GPL/NC 元件僅設計參考、不嵌入；借用件逐項 pin 版並審查供應鏈。

## 授權
All rights reserved，公開參照不授權商用，待 Owner 定版，見 `LICENSE`。第三方元件依其原授權。

## 證據
意圖總表、全域總表、原生復用報告見 `docs/`；審查與自驗收收據見 `audit/`（TEST_ENV_ONLY）。
