---
name: storyforge-eval
description: Measure StoryForge+toolchain vs native real performance before/after upgrade; paired on/off, blind scoring, baseline ledger for self-iteration. Use when evaluating, benchmarking, regression-testing or upgrading StoryForge.
---

# StoryForge 真實表現 & 能力實測

## 目的
升級前記錄「現版+工具鏈 vs 原生」表現成基線；升級過程對照基線自研究、自迭代；驗收須核心指標逐項不退於前版、盲評勝率≥60%勝原生（tie-band內不宣稱勝）。

## 協議（不可省）
1. Paired on/off：Arm N 原生單指令；Arm S StoryForge+工具鏈，預算原生2–5x，成本帳單位=token+search/open次數+牆鐘分鐘，倍數與品質delta並報，超5x停損揭露。
2. 同模型/同操作者/同任務文/同交付規格；順序隨機；產出匿名。
3. 任務集12（公開7+密封holdout5，60/40）；holdout題目密封保管於Owner處、repo只commit其sha256承諾（evals/tasks/holdout.sha256），揭封須留紀錄，修補後只跑holdout驗證不調參。
4. 確定性verifier優先（evals/verifier.py）：結構/字數/台詞/矛盾回收/承諾覆蓋；judge只評verifier測不到者。
5. 盲評：匿名+隨機序+換序雙跑+聚合≥3或作者終裁；差≤3判平局；負效應逐任務報。
6. 指標：ConStory一致性CED、逐章退化斜率、承諾存活帳本、trigger recall≥80%/誤觸≤10%、QMD中文Recall@3。
7. 基線帳本：每版寫 evals/baseline/<version>.json（任務分數/成本/勝率/verifier），升級版必須核心指標逐項≥前版且勝率≥60%勝原生才發布；任一核心指標退步即RCA修補回歸，不得以平均掩蓋。

## 自迭代迴圈
跑基線→找負效應/斷鏈任務→CKRS研究修法→改skill/工具鏈→公開集回歸→holdout驗證→更新基線帳本→推送repo證據。

## 門檻
通過：盲評勝率≥60%、verifier不劣、成本≤5x、trigger達標。平局：降級治理庫。停損：負效應≥1/3或成本>5x。
商業價值不以評分冒充，須市場層（留存/完播/榜單）另測。
- 盲評稿須剝檔頭/來源字樣後再匿名（v0.3）。
