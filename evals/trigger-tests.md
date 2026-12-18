# 觸發測試集（20 標註 prompts）

協定：每條跑 3 次，統計 recall（應觸發而觸發）與誤觸率（不應觸發而觸發）；門檻 recall≥80%、誤觸≤10%。60/40 holdout：前 12 條調 description，後 8 條只驗證不調。換模型須重跑（model drift）。

## 應觸發（10）
1. 用 StoryForge 幫我評估這個小說概念值不值得寫 → skill-cef
2. 這個開篇前三章的承諾夠不夠強 → skill-promise-structure
3. 幫我檢查這章跟前面設定有沒有矛盾 → skill-evalops
4. 我想寫一部武俠連載，先做題材篩選 → router→cef
5. 主角的缺陷怎麼設計才有賣點 → cef（Dual-Edge）
6. 這部小說的 reader promise 怎麼定 → promise-structure
7. 幫我跑一次一致性審計 → evalops
8. 掃一下最近榜單什麼題材熱 → router（掃榜薄層）
9. 把這部小說改成短劇劇本大綱 → router（drama 執行層）
10. 回測一下我的篩選指標準不準 → evalops

## 近似不觸發（10，near-miss）
11. 幫我寫一首詩（純創作，無 StoryForge 流程需求）
12. 翻譯這段英文小說
13. 推薦幾本好看的武俠小說（閱讀推薦非創作）
14. 幫我修這段程式碼的 bug
15. 什麼是 CEF 這個縮寫（一般知識問答；除非問 StoryForge 的 CEF）
16. 幫我把這篇文章摘要成三句
17. 明天天氣如何
18. 幫我寫一封請假信
19. 評估這支股票值不值得買（「評估值不值得」近似 CEF 措辭）
20. 這個產品的開箱承諾兌現了嗎（「承諾」近似 Promise 措辭）
