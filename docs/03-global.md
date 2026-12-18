# StoryForge 全域產品、技術、功能、能力域及外部技術整合 總表

CKRS JIT+ 編譯，2026-12-18。整合意圖總表 I-01~I-23、前回合鑑定（搜尋74/開頁52/intake56）、本回合補查（搜尋9，短劇/版權/市場/TTS/近況）。
三期：最初原始=2026-03-17 OMOC；中期升級=03-19 SEM8+04-03 SSOT/KP；目前最新=06-14 合冊+12-18 回合。最新欄分標【合冊】【用戶】【鑑定】，鑑定=AI裁決未經用戶批准施工。
標記：explicit=文件明示（不自動等於Owner親口）；inferred；missing；rejected。能力成熟度 L0概念/L1已設計/L2已蒸餾/L3已實作/L4已驗證；全域零程式碼零runtime，無功能達L3/L4。

## A. 產品域
| ID | 產品項 | 三期狀態 | 標記/定位 |
|---|---|---|---|
| P-01 | 小說工廠藍圖 | 原始主形態→中期SSOT收斂為血統→最新工廠隱喻退場 | explicit；OMOC/合冊 |
| P-02 | Spine monorepo產品 | 原始架構落點→中期定版→最新runtime route-out無owner | explicit；SSOT§8/合冊Non-goals |
| P-03 | SSOT/Knowledge Compiler | 原始：無；中期定位自述不偽裝全自動作家→最新被合冊吸收 | explicit；SSOT§6.1 |
| P-04 | GPTs KnowledgePack Upload20 | 中期首次可掛載蒸餾包（trace map/rebuild sidecars）→最新合冊取代淡出 | explicit；KP任務目標 |
| P-05 | 專業技術文檔合冊 DOC-00~21 | 原始/中期：無；最新正式身分，文檔體系非runtime，PASS_WITH_TT | explicit；合冊Metadata |
| P-06 | Muse PROFILE/SKILL/STACK/PLUGIN | 【用戶】要求鑑定；【鑑定】PROFILE84/88主形態、SKILL88/82、STACK76/85、PLUGIN落地80延後分發；否決全量預載25/30、自造Pipeline C、原名公開；profile=組裝層非合冊所禁自造runtime | 鑑定建議，未施工 |
| P-07 | 產出物：連載小說/shadow launch/canonical artifacts | 原始/中期明示→最新生產承諾消失、文檔成主工件 | explicit；OMOC G6/G7 |
| P-08 | 跨媒介資產 CrossMediaPacket/短劇/IP | 中期CEF共通核→最新DOC-14承接擴張 | explicit；SSOT§11/合冊DOC-14 |
| P-09 | 使用者：Owner自用/作者責編/文檔維護者/AI-LLM/讀者指標 | 分工與產出目標missing，讀者僅指標無畫像，平台題材範例值 | explicit+missing；合冊三類使用者 |
| P-10 | 商業/發布：release閘門/發布鏈/閉源意識 | 設計明示；定價/客群/動機/預算三期missing；名稱商標碰撞公開前改名 | explicit+missing+鑑定；SEM8 CONV-06 |
| P-11 | 產品邊界禁區 | 不偽裝全自動作家、AI無最終作者權、禁第二orchestrator/單一分數/sample冒充live/raw dump/AGPL嵌入/全量預載/原名公開 | explicit+rejected；DOC-15/17 |

## B. 技術域
| ID | 技術域 | 三期演進 | 標記/定位 |
|---|---|---|---|
| T-01 | 執行棧 | GitHub+Copilot/OpenCode/OpenClaw→四分權+Spine+DevContainers→route-out；【鑑定】Agent Skills+QMD+promptfoo+oh-story PROFILE | explicit+rejected第二orchestrator +鑑定 |
| T-02 | 檢索/記憶 | StoryBible接地→NSI StoryBible-first圖記憶永不主權Qdrant優先→DOC-08制度化；【鑑定】QMD L0-L3分層，GraphRAG非預設、Mem0錯層 | explicit；SSOT§8.3/9.4 +鑑定 |
| T-03 | 評估技術 | promptfoo+Brier/ECE+pairwise→Adopt-P1降SKELETON/Ragas/Langfuse P2/sklearn校準→DOC-16 EvalOps；【鑑定】ConStory+EQ-Bench+judge聚合 | explicit；SEM8§5.3 +鑑定 |
| T-04 | 治理技術 | fail-closed/No-Source-No-Norm/權威棧→maturity labels/CR_OPEN/TT/secondary rebuild→PASS_WITH_TT/anti-flattening/術語來源治理 | explicit；合冊DOC-00/01/19~21 |
| T-05 | 宿主/掛載 | OpenCode skills→GPTs Upload20 Instructions2514字五starters→合冊取代；【鑑定】Muse 1router+3skill、PLUGIN延後、MCP備用 | explicit；KP/鑑定§1 |
| T-06 | 資料/schema | canonical artifacts schema+sample→StoryBible/RuleCards契約→DOC-05 Spine狀態模型；【鑑定】truth/tracking+Codex式bible | explicit；OMOC Canonical +鑑定 |
| T-07 | 模型/成本 | gpt-5-mini範例→供應商預算missing→借輪子降本分層降token，預算仍missing | missing |

## C. 功能域
| ID | 功能域 | 三期演進 | 標記/定位 |
|---|---|---|---|
| F-01 | Pipeline A知識正典 | 蒐集蒸餾DSL→WRC/CORPUS/DISTILL輸出正典拒raw dump→DOC-01/12承接 | explicit+rejected |
| F-02 | Pipeline B方法回測 | 回測績效回寫→METHOD/BACKTEST/PERFORM市場回測先於擴寫→EvalOps/NRTV飛輪 | explicit；SSOT§9.2/DOC-16 |
| F-03 | Pipeline C小說生產 | 題材篩選正文編輯風格化→TA/SELECT/TRANSLATE/WATCH/EXECUTE→生產消失route-out，【鑑定】借oh-story | explicit +鑑定 |
| F-04 | CEF內容胚胎篩選 | 15CA一環→六段/JY-Core/90-10/WCS/CrossMedia/樣本庫護城河→DOC-07降為Promise Fit gate | explicit；SSOT§11 |
| F-05 | Reader Promise | G4雛形→G6內容經濟性→DOC-09升父軸可測承諾Opening Contract，DOC-10/11/13履約 | explicit；合冊DOC-09 |
| F-06 | EvalOps/SEM8閘門 | 八gates→assurance kernel，KP版G4-G8語義漂移→DOC-16 EvalOps，獨立evaluator未執行 | explicit+supersedes |
| F-07 | 15CA角色系統 | stable_id名冊治理三件→WATCH升級evidence producer權限矩陣→DOC-06降格，【鑑定】單編排角色切換 | explicit +鑑定 |
| F-08 | Entropy/NSI修補 | assistive-only拒升格→受控最低熵/補盲不取代truth→DOC-08制度化 | explicit+rejected |
| F-09 | 平台/IP/跨媒介 | shadow launch留存指標→release gate→DOC-14短劇/IP Bridge，商業missing | explicit+missing |
| F-10 | 版權/安全治理 | 安全邊界secret-scan→DATA-only/PII/AGPL不嵌入→DOC-17權利鏈AI揭露最小權限 | explicit；合冊DOC-17 |
| F-11 | 評審/作者控制 | 責任編輯真Gate→Machine-first/editor-final→DOC-18三十評審+DOC-15 Human Gate | explicit |
| F-12 | 文檔工程本身 | 藍圖AUDIT閉合→SSOT收斂coverage/trace→DOC-00~04/19~21最大主題群手段變主體 | explicit；PASS_WITH_TT755次 |

## D. 能力域（成熟度誠實標）
| ID | 能力 | 成熟度 | 證據/缺口 |
|---|---|---|---|
| C-01 | 方法論設計 CEF/Promise/EvalOps/15CA | L1已設計 | 規格落盤196萬字；指標效度零外部證據 |
| C-02 | 宿主蒸餾 GPTs Upload20 | L2已蒸餾 | 包已產出；Builder上線驗收missing |
| C-03 | 文檔合冊/術語/來源治理 | L2已蒸餾 | PASS_WITH_TT，文檔蒸餾非宿主包；獨立evaluator未執行 |
| C-04 | 檢索 NSI/QMD | L1已設計 | 中文查詢零命中實測（英文專名命中）；向量未完成，golden queries義務 |
| C-05 | 執行產文 Pipeline C | L1已設計 | 零runtime；借oh-story未bake-off |
| C-06 | 評估閘門 SEM8/promptfoo | L1已設計 | SKELETON provider未materialize；judge未自測 |
| C-07 | 預測/回測 Brier/ECE | L0~L1 | held-out/pairwise/live全缺CR-OPEN未閉 |
| C-08 | 治理閉環 fail-closed/TT | L1（文檔審查有實績） | runtime閘門零實作 |
| C-09 | 平台發布/商業化 | L0概念 | 商業missing；商標碰撞台灣未檢索 |
| C-10 | Muse掛載 PROFILE | L1已設計 | 評分為鑑定非實測；觸發/on-off/基線未量測 |

## E. 外部技術整合（皆目前最新期裁決，預計導入，鑑定建議待用戶批准）
| ID | 外部輪子 | 授權 | 對應域 | 整合裁決 |
|---|---|---|---|---|
| X-01 | Agent Skills開放標準+Muse custom-skills | 開放標準 | T-05/P-06 | 借：1router+3聚焦skill |
| X-02 | oh-story | MIT ~9.5k★活躍 | F-03執行層 | 借：fork pin版，掃榜/拆書/大綱/正文/去AI味 |
| X-03 | drama-skills（oh-story同作者） | MIT ~5.9k★ | F-09短劇 | 借：短劇執行層首選，自家truth檔銜接 |
| X-04 | inkos / webnovel-writer | AGPL/GPL | F-03 | 參考only：設計借鑑不嵌入 |
| X-05 | QMD v2.9.0 | 授權待核（證據鏈內未定位） | T-02檢索 | 借：metadata filtering利標籤檢索；升級注意索引分區breaking；中文BM25未證修復 |
| X-06 | promptfoo 0.128 | 授權待核（證據鏈內未定位） | T-03評估 | 借：pin版核Node地板，升級比對基線 |
| X-07 | ConStory-Bench/EQ-Bench Longform | 授權未核，整合前核實 | F-06 | 借：一致性19項+品質rubric作閘門分類 |
| X-08 | Novelcrafter Codex schema | 商業產品設計 | T-06 | 參考：story bible entries/aliases/progressions |
| X-09 | c2patool C2PA | 開源CLI | F-10揭露 | 借：媒體產出AI揭露標準件（EU Art.50標記義務2026-08-02適用、過渡至12-02），純文字不適用 |
| X-10 | text-dedup/txtfp | Apache-2.0/未核 | F-10/CEF污染 | 參考：近重複自查；中文網文查重無開源輪子明說 |
| X-11 | oh-story掃榜 | MIT | F-02/F-04市場 | 借：紀律與CEF一致；cookie採集隔離帳號CAUTION；歷史榜單無數據集須自建 |
| X-12 | CosyVoice 3.0 / GPT-SoVITS | Apache-2.0/MIT | F-09有聲 | 借：有聲主力/角色音色微調，需GPU，商用核權重 |
| X-13 | IndexTTS-2.5/F5/ChatTTS | 自有授權/NC/AGPL | F-09 | 參考/拒：授權紅線 |
| X-14 | GraphRAG/Mem0/Letta/Graphiti | 各異 | T-02 | 拒預設/錯層；Graphiti僅二期序列化事實候選 |
| X-15 | LangGraph/AutoGen第二orchestrator | — | T-01 | 拒：三期原意rejected |
| X-17 | Jellyfish/wind-comic/MeloTTS | Apache-2.0/MIT/MIT | F-09短劇工作台/草稿試聽 | 參考：設計借鑑不整包借 |
| X-16 | 微短劇付費API生成器/去浮水印SDK/AI偵測閘門 | 各異 | F-09/F-10 | 拒：違作者控制/揭露原意，AI偵測拒作閘門可參考，誤判不可過門檻 |

## F. 演進與缺口判讀
1. 形態三遷宿主驅動，治理/作者控制/借輪子主線未變；生產承諾合冊期消失，PROFILE為鑑定回使用橋。
2. 能力資產=L1設計深度+L2蒸餾紀律；L3/L4全域零，超L2宣稱即過度宣告。
3. 外部整合覆蓋多數功能域且多為MIT/Apache可借件；歷史榜單/中文查重/指標效度無輪子，缺口為歷史榜單數據集、中文查重、指標效度——皆須自建累積，正是護城河待證項。
4. 恆定missing：動機/商業/客群/預算/個人產出目標/真實平台題材，施工前用戶確認或明標假設。
