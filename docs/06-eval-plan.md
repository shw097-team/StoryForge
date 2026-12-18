# StoryForge 真實表現 & 能力實測方案（2026-12-18）
掛載：CKRS JIT+（E1/E2 lane，search12/open4，窗2026-11-01後；方法論LEGACY誠實標）+ PA-ASES AMBP + FDE。
預算：用戶授權受控高容許 原生2–5x；成本倍數與品質delta並報，超5x即停損揭露。

## 判準（對齊原意）
單一指令最佳專業交付：商業價值+專業規格故事/小說/劇本。不是測檢索量、不是測防禦、合成深度屬操作者須同人同模型控制。

## 對照設計（paired on/off，SkillsBench範式）
- Arm N 原生：Muse原生能力，單指令，無StoryForge skill、無工具鏈，允許原生搜尋/子代理。
- Arm S StoryForge：PROFILE四skill+oh-story/drama+QMD+promptfoo+EvalOps閘門，預算2–5x。
- 控制：同模型、同操作者、同任務文、同交付規格；任務順序隨機；產出匿名盲評。
- 負效應逐任務報，不只報平均（SkillsBench +16.6pp但有負任務）。

## 任務集（12任務，60/40 holdout）
公開集7：①劇本重構（岳家軍類）②原創短篇大綱→首章③網文開篇3章④短劇分集大綱+首集⑤概念篩選（10概念CEF裁決）⑥長篇一致性修補（植入矛盾稿）⑦承諾履約改稿。
Holdout5：密封，跑前不揭，防過擬合（trigger/檢索同理）。
每任務附確定性verifier：台詞數/字數/結構欄位/矛盾植入回收率/承諾清單覆蓋，程式檢查優先於judge。

## 指標三層+市場層
1. 一致性：ConStory 5類19子型 CED/GRR+證據鏈（Checker F1 0.678，須人工抽核）。
2. 長篇品質：EQ-Bench式逐章rubric+退化斜率（弱模型章節跌43%，測斜率非單章）。
3. 承諾存活：NCP式 truth-tracking帳本查核（最佳模型20turn存活42%為外部基線）。
4. 觸發/檢索：trigger 20題x3+near-miss，recall≥80%/誤觸≤10%；QMD中文golden30題 Recall@3，BM25零分則標vector-only。
5. 市場層（後段）：留存曲線/完讀（Ream完讀40.8%口徑）、榜單同口徑多期掃榜、短劇完播漏斗（爆款率0.47%/完播<15%，測漏斗非產出量）。

## 盲評協議
匿名+隨機序+換序雙跑（judge flip11–14%、κ0.51、換序最高98%翻轉）+聚合≥3 judge或作者終裁；tie-band：差≤3分判平局不宣稱勝；Bradley-Terry彙總；作者評分與judge分軌報告。

## 門檻/停損
- 通過：S臂盲評勝率≥60%且確定性verifier不劣、成本≤5x、trigger達標 → PROFILE升級正式版、擴L1蒸餾。
- 平局：差在tie-band → 降級為檢索/治理庫，不宣稱產文增益。
- 停損：S臂負效應任務≥1/3或成本>5x或trigger recall<50% → 修router/skill後重跑公開集，holdout不動。
- 商業價值：本方案只證交付品質增益；商業須市場層實測（發布留存/完播）另案，不以評分冒充。

## 執行計畫（FDE）
P0 備料（1天）：任務集+verifier+golden queries密封holdout、promptfoo config（關telemetry/--no-cache）。
P1 公開集雙臂跑（2–3天）：逐任務成本帳（search/open/token/牆鐘）。
P2 盲評+聚合（1天）：換序雙跑、作者終裁。
P3 holdout驗證+RCA修補+回歸（2天）。
P4 報告+AMBP修訂+repo更新；市場層掃榜落盤同步啟動（時間不可逆）。
