# 全域原生能力復用、外部技術整合與最小自建工程 研究報告

CKRS JIT+，2026-12-18。整合意圖總表 I-01~I-23、全域總表 P/T/F/C/X 57列與兩份研究報告；本回合四線平行搜尋2026-11-01後最新資料：L1宿主原生（搜尋8開頁2）、L2執行層（搜尋5開頁1）、L3檢索評估治理（搜尋8）、L4最小自建反證（搜尋8）。證據OPERATOR_FED_NOT_DIRECT_FETCH+LOCAL_SOURCE，source_quality逐線申報於local/L1~L4；鑑定建議未經用戶批准施工，missing不補寫。

## 1. 總裁決
StoryForge規劃中，機制層與執行層多數可復用外部原生能力，四類必自建，我方自建應壓縮到四類薄層：方法論蒸餾內容、判準/rubric文本、驗證集與門檻、真相源schema與權利鏈紀錄。無引擎級自建：不建orchestrator、不建狀態機、不建檢索引擎、不建評估harness、不建產文管線、不建查重平台。邊界判準（L4反證）：效度/真相/控制權/累積資產必自建，執行/採集/格式/分類法可借；全借等於把護城河與作者權一起外包。

## 2. 宿主原生復用（L1）
Agent Skills標準（2026-10捐AAIF）漸進揭露三段解掛載與全量預載否決，我方只寫SKILL.md內容。Muse（已核一手）原生skills import/validate、subagent平行（預設8可調64、worktree隔離）、observers、17事件hooks可block、MCP代管OAuth、headless exec、排程（/loop/CronCreate，7天過期限制）；Muse本體對應能力在本證據鏈內待核，施工前逐宿主核實。15CA角色（F-07）、治理閘門（T-04）、執行棧（T-01）皆薄封裝。Claude Code/Copilot/Codex原語同構，但跨宿主可攜僅SKILL.md本體，hooks/agents/memory路徑各異須逐宿主封裝；hooks+permissions為唯一確定性保證，memory/觸發為model-decided。Agent Plugins 1.0一包多宿主但需第二manifest、v1無hooks/權限/簽章，分發延後。證據限制：CURRENT_PRIMARY 2源，其餘社群對照官方docs，施工前逐宿主核實。

## 3. 執行層原生復用（L2）
oh-story 14 skills（MIT、9,514★一手核實）原生覆蓋F-03全鏈：掃榜/拆書/大綱細綱/正文/去AI味/封面/發布/import/review/dashboard，狀態檔唯一源+雙時間線+確定性檢查腳本；裁決：自家canonical schema為真相源，oh-story狀態檔為投影/轉接層（解L2直接採用與L4真相源不可外包之矛盾）。drama-skills（MIT）覆蓋F-09短劇全鏈，五份Markdown真相源+付費生成確認閘門。inkos（AGPL）/webnovel-writer（GPL）設計已被oh-story同構覆蓋，僅參考。生態紅海244~849件，盲測品質宣稱須自測。薄層僅四件：CEF/Promise rubric注入細綱契約、掃榜落盤累積樣本庫、Human Gate+成本receipt、狀態欄位對照與fork pin維護。風險：cookie帳號隔離、上游迭代pin版、品質未bake-off、腳本供應鏈審查、62題材包與CEF審美衝突須裁剪、drama付費樣片約40元/68秒成本量級。

## 4. 檢索/評估/治理/媒體原生復用（L3）
授權核實補齊：QMD MIT、promptfoo MIT、DeepEval Apache-2.0、text-dedup Apache-2.0、CosyVoice Apache-2.0碼+權重；待核c2patool/ConStory/EQ-Bench/GPT-SoVITS權重。QMD原生覆蓋T-02（混合檢索+MCP五工具+metadata filtering，中文換Qwen3-Embedding），薄層只剩frontmatter schema+golden queries，中文BM25修復未證。評估promptfoo/DeepEval擇一或互補不自寫harness，ConStory 19子型+EQ-Bench rubric作分類，薄層為中文prompt集+門檻校準。治理rulesets/required checks/Actions全原生，硬限制merge queue個人帳號不可用退回required checks、私有repo rulesets須Pro/Team、skipped check算pass、QMD MCP須localhost綁定、模型約2GB、C2PA cert取得成本。媒體c2patool揭露、CosyVoice/GPT-SoVITS有聲直接部署，薄層為簽名cert與聲線同意權利鏈。

## 5. 復用對照表（主要規劃域；F-02回測/F-08 Entropy/F-11評審/F-12文檔工程/P-10商業改名見§6與前回合）
| 規劃域 | 外部原生能力 | 我方最小薄層 |
|---|---|---|
| T-05掛載/P-06產品形態 | Agent Skills標準+宿主custom-skills | router+3 skill內容蒸餾 |
| T-01執行棧/F-07 15CA | 宿主subagent/hooks/permissions | 角色prompt+閘門判準腳本 |
| F-03 Pipeline C | oh-story 14 skills+狀態檔 | CEF/Promise rubric注入+Human Gate |
| F-09短劇/IP/有聲 | drama-skills+CosyVoice/GPT-SoVITS | truth銜接+聲線權利鏈 |
| F-01/F-04掃榜篩選輸入 | oh-story掃榜/拆書 | 落盤累積樣本庫+CEF指標 |
| T-02檢索 | QMD混合+MCP+metadata | frontmatter schema+golden queries |
| T-03/F-06評估 | promptfoo/DeepEval+ConStory/EQ-Bench | 中文prompt集+聚合協定+門檻 |
| T-04治理 | GitHub rulesets/checks/Actions | 判準文本+receipt紀律 |
| F-10版權揭露 | c2patool C2PA+text-dedup指紋 | cert+來源定位+判讀標準 |
| T-06資料schema | oh-story狀態檔/Codex式bible參考 | canonical schema+轉接層 |

## 6. 最小自建清單（鑑定建議，七件不可外包；與L4七件對照：本清單併入查重自查於第7件）
1. 方法論蒸餾內容：router+3聚焦skill+L1摘要（效度主張的載體）。
2. CEF/Reader Promise指標定義與回測驗證（護城河待證，外部無等價物）。
3. EvalOps閘門設計：聚合協定（judge flip13.6%需約11次）、rubric、失敗→回歸閉環；借runner不借判準。
4. 觸發/on-off驗證harness與測試集（觸發機率性、crowded out、model drift）。
5. canonical state schema與轉接層（借用件格式私有演進，真相源不可外包）。
6. 累積資產：樣本庫分級+歷史榜單時間序列（無數據集、時間不可逆，優先啟動掃榜落盤）。
7. 作者控制權閘門、供應鏈紀律與中文查重自查路線：Human Gate路由、pin commit/hash、逐檔審查、拒binary、授權快照（TrojanPony 487 repos、授權會變、bus factor1、breaking35.5%）；查重無開源服務，自查=近重複指紋+來源定位+判讀標準（相似度≠抄襲結論），不自造查重平台。

## 7. 工程量與順序
最小最簡最薄最快路徑（工期沿前回合鑑定）：Phase1只做清單1+4+檢索薄層（1-2週，觸發/檢索/on-off門檻止損）；Phase2接oh-story/drama-skills+評估閘門（2-4週，同預算勝基線）；Phase3回測證明+改名+分發（4-8週）。樣本庫/榜單累積（清單6）應於Phase1即啟動定期落盤，因時間不可逆。維護成本誠實計：fork pin自持修補與升級回歸基線為借用的隱性自建，不可宣稱零維護；運行成本量級含judge約11次聚合、GPU、drama付費API、CI judge外送。定期掃榜落盤用宿主排程原生件（注意過期限制）。missing（動機/商業/客群/預算/個人產出目標/真實平台題材）施工前用戶確認。
