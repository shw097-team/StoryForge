# AGENTS.md — StoryForge 工程代理守則

## 主用版
v0.3.0 為主用版，main 為唯一主線。升級須過 eval 基線：核心指標逐項不退前版、盲評勝率≥60% 勝原生、成本≤5× 原生；tie-band（差≤3）不宣稱勝。

## 施工紀律
- 借輪子優先：執行/檢索/評估用 STACK 鎖版輪子（stack.lock.json pin），不自建引擎；自建僅限方法論蒸餾、指標定義、閘門設計、狀態 schema、累積資產。
- 本地 GPU 弱：禁用本地 GPU 工具，改雲端免費方案；安裝前先掃描本地避免重複。
- 供應鏈：第三方 skill 先審查（無 binary、無 download-and-run），pin commit/hash；AGPL/GPL 僅設計參考不嵌入。
- 私人創作素材不得入公開 repo；範例一律中性虛構。
- 憑證永不入 repo/記憶/回覆；推送用 extraheader，不寫入 remote URL。

## 產文閘門
- 定案優先於生成便利：作者定案（台詞/結局/尺度）不得稀釋；平台過審用生成端手法，成片不減。
- 交付前必跑：verifier、人物生死/道具帳掃描、連戲帳附錄、承諾清單覆蓋。
- 修補後回歸全掃描，修補引入新矛盾為最高優先缺陷。

## 實測紀律
- paired on/off、同模型同操作者、匿名剝檔頭、換序雙 judge、負效應逐任務報、成本倍數揭露。
- holdout 密封保管、repo 只存 sha256；揭封留紀錄。
- 單任務結果不泛化；商業價值須市場層實測，不以評分冒充。

## 文件衛生
- 報告入 docs/ 編號續增；審查收據入 audit/；計畫入 docs/plans/；根目錄只留 README/AGENTS/LICENSE/manifests。
- 每版更新 evals/baseline/<version>.json 與 plugin version（雙 manifest 同步）。
