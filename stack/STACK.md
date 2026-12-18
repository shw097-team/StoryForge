# StoryForge STACK — 外部輪子整合

原則：機制與執行多數復用外部原生能力；我方僅自建薄層（蒸餾內容、判準、驗證集、真相源 schema、累積資產、作者閘門）。借用紀律：fork pin 版自持修補、pin commit/hash、逐檔審查、拒 binary/download-and-run、授權快照存檔；升級前跑回歸基線。版本與授權以 `stack.lock.json` 為準，整合前回 repo 核實。

| 輪子 | 授權 | 用途（對應域） | 整合方式 | 風險 |
|---|---|---|---|---|
| oh-story | MIT | 執行層：掃榜/拆書/大綱細綱/正文/去AI味/封面/發布（F-03） | 預計 fork pin 版（尚未整合）；狀態檔為投影層，自家 schema 為真相源 | 上游迭代快；掃榜 cookie 帳號須隔離；品質未 bake-off |
| drama-skills | MIT | 短劇執行層：改劇本/分鏡/生圖生視頻提示詞/剪輯（F-09） | 預計 fork pin 版（尚未整合）；檔案交接自家 truth | 付費生成 API 成本；與 oh-story 不共享狀態 |
| QMD | MIT | 原典檢索：混合檢索+MCP+metadata filtering（T-02） | 直接部署；我方供 frontmatter schema+golden queries | 中文 BM25 修復未證；索引分區 breaking；MCP 須 localhost 綁定 |
| promptfoo | MIT | 評估 runner：YAML 矩陣/確定性 assertion/judge 聚合（T-03/F-06） | pin 版部署；我方供中文 prompt 集+門檻 | 0.128 breaking（Node 地板/Responses API）；升級比對基線 |
| DeepEval | Apache-2.0 | 評估備選：pytest/G-Eval/DAG judge | 與 promptfoo 擇一或互補，不自寫 harness | judge 效度仍須自家校準 |
| CosyVoice | Apache-2.0（碼+權重） | 有聲主力：zero-shot 克隆/跨語言（F-09） | 直接部署（需 GPU）；我方供聲線同意權利鏈 | GPU 成本；商用核權重條款 |
| GPT-SoVITS | MIT（權重待核） | 角色音色微調 | 直接部署；商用前核權重授權 | 權重授權未單獨標註 |
| c2patool | 待核 | 媒體 AI 揭露 C2PA 簽名（F-10） | 標準件部署；我方供 cert+provenance 紀錄 | 純文字不適用；cert 取得成本 |
| text-dedup | Apache-2.0 | 近重複指紋自查（F-10/CEF 污染） | 參考演算法；維護趨緩 pin commit | 非中文網文查重服務；相似度≠抄襲結論 |
| inkos | AGPL-3.0 | 設計參考：truth files/37 維審計 | **參考 only，不嵌入** | 穩定性未解；授權紅線 |
| webnovel-writer | GPL-3.0 | 設計參考：合同-提交-投影 | **參考 only，不嵌入** | 維護/宿主遷移風險 |
| IndexTTS-2.5 / F5-TTS / ChatTTS | 自有授權 / 權重 NC / AGPL | TTS 參考 | **參考/拒**，不整合 | 授權紅線 |

## 拒用清單
第二 orchestrator（LangGraph/AutoGen 作編排層）、GraphRAG 預設、Mem0/Letta 錯層記憶、微短劇付費 API 生成器（零人工閘門）、去浮水印 SDK、AI 偵測作閘門（誤判不可過門檻，僅參考）、全量預載、原名公開發布（商標碰撞，公開前改名）。

## 無輪子、必須自建（見 profile 最小自建七件）
歷史榜單數據集（定期掃榜落盤累積，時間不可逆）、中文查重自查路線、CEF/Promise 指標效度、EvalOps 閘門設計、觸發驗證 harness、canonical schema、作者閘門與供應鏈紀律。
