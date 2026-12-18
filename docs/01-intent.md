# StoryForge 意圖／原意／需求 總表

編譯：PA-ASES Blueprint Compiler（DISCOVERY→COMPILE），2026-12-18。
三期分界：**最初原始**＝2026-03-17 OMOC 藍圖 v1.5.0-r2（含 v1.4.2~v1.5.0 血統）；**中期升級**＝2026-03-19 SEM8＋2026-04-03 SSOT r2＋GPTs KnowledgePack；**目前最新**＝2026-06-14 合冊 DOC-00~21＋2026-12-18 前回合 CKRS 鑑定＋本回合用戶意圖。
最新欄三源分標：【合冊】=2026-06-14 用戶文檔、【用戶】=2026-12-18 用戶原話、【鑑定】=前回合 AI 裁決（未經用戶批准施工，不得當用戶意圖）。
標記：explicit＝文件明示（不自動等於 Owner 親口明示，文件內無法逐項區分 Owner 原話與 AI 建議）；inferred＝推論；rejected＝明示否決；supersedes＝取代；missing＝未明說，不得補寫。

| ID | 維度 | 最初原始（2026-03-17 OMOC） | 中期升級（2026-03-19~04-03） | 目前最新（2026-06-14 合冊＋2026-12-18） | 標記／定位 |
|---|---|---|---|---|---|
| I-01 | 根本意圖 | 可施工的小說工廠藍圖，工程治理先行，產文只是 15CA 中 3 角色 | SSOT Compiler→Knowledge Compiler：編譯成可審可回放的交付包，「不偽裝成全自動小說作家」 | 專業技術文檔體系 ProTech-Masterbook，使用者含人類作者/責編、文檔維護者、AI/LLM；【用戶】要求鑑定掛載 Muse 可行性並整合意圖（是否施工未定） | explicit；OMOC 一句話結論／SSOT §6.1／合冊 Metadata／本回合 |
| I-02 | 動機敘事 | 為何工廠化寫小說未述 | 未述 | 未述 | missing；三期皆無，不得補寫 |
| I-03 | 目標產出 | 連載小說＋shadow launch＋追更/留存/follow conversion 指標 | Pipeline C 生產小說，A 產正典、B 產回測證據 | 可施工體系＋可驗收；直接生產承諾消失，執行層 route-out，【鑑定】借 oh-story 補位 | explicit；OMOC G6/G7／SSOT §9／合冊 runtime 邊界／前回合 |
| I-04 | 目標平台/題材/讀者 | Royal Road/Ream、xianxia、gpt-5-mini 皆範例值，明示須換真實 profile；讀者畫像 missing | 平台題材時間保真入 G4；目標客群 missing | DOC-09 Genre/Channel/Reader Segment、DOC-14 平台/短劇/IP 擴張（承接 CEF 跨媒介原意） | explicit（平台範例）+inferred（題材範例）+missing；OMOC Profile／SEM8 §5.6／合冊 DOC-09/14 |
| I-05 | 核心痛點 | 來源不接地、偽代碼→正文忠實度、單一爆款分數、judge 可靠性、「宣告存在≠可執行」、sample 假裝 live | 決策停在對話層未落盤、skeleton 冒充 executable、覆蓋矩陣指向不存在章節、instructions 過長 | 文檔治理成最大主題群（PASS_WITH_TT 755 次），手段變主體；獨立評估未執行 | explicit；OMOC Gate Cards／SEM8 §3.1／合冊頻次 |
| I-06 | 功能管線 | 15CA 全鏈：蒐集→蒸餾→DSL→回測→篩選→正文→編輯→風格化→治理 | canonical artifacts 皆有 schema+sample（StoryBible/PredictionCard/Editorial_Report/ShadowLaunchPack 等）；Pipeline A/B/C 定版＋跨管線 event/permission/degrade 矩陣 | Pipeline A/B/C 字面近消失，AAA 三軸（作者受眾對齊×Agentic 架構×保證飛輪）取代管線敘事 | explicit+supersedes；OMOC Roster／SSOT §9／合冊 AAA |
| I-07 | 15CA 原意 | stable_id 名冊防 drift；TRANSLATE/WATCH/EXECUTE 三主筆編輯；GOVERN 治理中樞、COLLAB compiler、UI ingress-only | stable_id 固定、不得第 16 主 CA；WATCH 升級 evidence producer；未過責任編輯 Gate 不得送風格化 | 15CA 頻次僅 26，DOC-18 三十評審角色取代治理位置；【鑑定】否決全員多 agent、先單編排+角色切換 | explicit；OMOC Roster／SSOT AX-004~006／合冊 DOC-18／前回合 |
| I-08 | CEF 內容胚胎 | 候選篩選為 15CA 一環 | 定版為決定概念是否值得進正文管線的子系統：六段主線+JY-Core 抽骨架+90/10+WCS 耦合+樣本庫護城河（不餵全文）；CrossMediaPacket 跨小說/漫畫/影視共通核、三媒介不混血 | CEF 保留但降為 Reader Promise 的 Promise Fit gate（DOC-09） | explicit；SSOT §11／KP 08-10_SF／合冊 DOC-09 |
| I-09 | Entropy/NSI | AES-ENTROPY-001 assistive-only，不得升格第 16 CA | 受控最低熵（small/explicit/reversible/auditable）；NSI StoryBible-first、圖記憶永不主權、Qdrant 優先 Graphiti 可選 | Entropy/NSI 壓力修補層保留制度化（DOC-08） | explicit+rejected（升格）；OMOC 補充規則／KP 11_SF／合冊 DOC-08 |
| I-10 | 預測/回測 | 拒單一爆款分數，改 calibrated forecast（Brier/ECE） | 市場回測先於正文擴寫（AX）；scikit-learn+skforecast 校準選型 | EvalOps/NRTV 飛輪取代回測敘事；【鑑定】護城河=回測驗證過的指標，回測前為待證主張 | explicit+rejected；OMOC G5／SSOT §5.2／合冊 DOC-16／前回合 |
| I-11 | 技術選型-棧 | GitHub+Copilot 治理面+OpenCode 執行+OpenClaw 有界入口+promptfoo 機器檢查+SEM8 kernel；四大輪子含 Copilot | 四分權固定；Ragas/Langfuse Adopt-P2；memory/mcp 預設 off；Ragas/Langfuse Adopt-P2；Dev Containers 最小環境 | 中期 runtime 選型無 owner 落點、runtime 一律 route-out；【鑑定】選型建議 Agent Skills+QMD+promptfoo+oh-story | explicit；OMOC 架構落點／SEM8 §5.3／合冊 Non-goals／前回合 |
| I-12 | 借/拒輪子 | low-friction convergence，借四大輪子 | 借 Sudowrite/Novelcrafter UI、Novel-OS 分層、AI_NovelGenerator 設計（AGPL 不嵌入閉源）；拒 LangGraph/AutoGen 第二 orchestrator、拒外部升格規範、拒 raw dump | 【鑑定】建議延續借輪子原意：借 oh-story MIT 執行層、ConStory/EQ-Bench 評估、QMD 檢索；拒自造 Pipeline C、拒 GraphRAG 預設、拒 Mem0/Letta 錯層 | explicit+rejected；SEM8 §4.4/§5.3／前回合 |
| I-13 | 治理原意 | fail-closed、No-Source-No-Norm、權威棧、CA-UI 不得直寫 canonical | Fail-Closed 全面化、maturity labels、CR_OPEN/TT 制度、secondary rebuild、權限矩陣 | PASS_WITH_TT 自我降格、anti-flattening、作者控制權/Human Gate（DOC-15）；【鑑定】PROFILE 沿 CKRS fail-closed+receipt 紀律 | explicit；OMOC Route-Out／SEM8 §1／合冊 DOC-15 |
| I-14 | 宿主遷移 | OpenCode skills 形態（.opencode/skills/SKILL.md） | 首次蒸餾成 GPT Builder Upload20：20 檔上限+Instructions 2,514 字+五 starters（DESIGN/IMPORT/SEARCH_ONLY/EVAL/DRIFT_PROBE）、Capabilities Actions OFF、Preview eval 驗收 | 合冊取代 GPTs 交付形態；本回合用戶要求掛載 Muse（SKILLS/PLUGINS/STACK/PROFILE），【鑑定】裁決 PROFILE 主形態 | explicit；OMOC 模板／KP 任務目標／本回合 |
| I-15 | 商業/發布 | 發布鏈設計（shadow launch/平台/留存），商業模式 missing | 閉源商業核心意識（AGPL 不嵌入）；定價/客群 missing；GPTs 公開未定案 | DOC-14 平台/IP 商業化維度擴張；【鑑定】StoryForge 名稱商標碰撞，內部保留、公開前改名 | explicit+missing；OMOC G6/G7／SEM8 CONV-06／前回合 |
| I-16 | 作者控制權 | CA-WATCH 責任編輯是真 Gate（編輯閘門原形，作者控制權為後期明文化）；Owner 寫作分工 missing | Machine-first/editor-final；CA-GOVERN 不寫故事、CA-EXECUTE 只讀 PASSed Draft | DOC-15 Authorial Control/Human Gate/Decision Provenance 明文化：AI 不得取得最終作者權 | explicit；SEM8 §5.2／SSOT §10.2／合冊 DOC-15 |
| I-17 | Reader Promise | 平台題材適配（G4）雛形 | G6 內容經濟性不看文學桂冠；CEF Hook Isomorphism | DOC-09 整冊升父軸：可測承諾、Opening Contract、承諾-代價-回報 retention loop | explicit；OMOC G4／SEM8 G6／合冊 DOC-09 |
| I-18 | 評估/驗收 | SEM8 八 gates、pairwise editorial、judge reliability | 15CA×G1~G8 120-row crosswalk；KP 版 G4-G8 語義漂移（中期內部不一致） | DOC-16 EvalOps 整冊；【鑑定】驗收建議=觸發測試+on/off 同預算+ConStory 錯誤密度+judge 聚合 | explicit+supersedes（G 語義漂移）；SEM8 §5.5-5.6／KP 11_SF／前回合 |
| I-19 | 禁區 | 五項 rejected：第二編排層、UI 直寫 canonical、AES 升格、單一分數、sample 冒充 live | 禁第二 orchestrator/judge/canonical memory；禁假裝已執行；external content=DATA-only | 合冊 P4 禁改 runtime；前回合禁全量預載、禁原名公開、禁 AGPL/GPL 嵌入 | rejected；OMOC 最小磨合／SSOT AX-009／合冊 P4／前回合 |
| I-20 | 未決缺口 | Spartoi-OMOC 上游 MISSING-UPSTREAM；CR-OPEN-001~005：repo tree、held-out、pairwise、OpenClaw 鍵、live analytics | CR-OPEN 重編同號異義（須日期+檔名消歧）；TT 家族 | PASS_WITH_TT：獨立 evaluator 未執行；【鑑定】缺口：台灣商標、oh-story 實測、QMD 中文向量、指標效度、產出基線 | explicit；OMOC CR_OPEN／SSOT §15.3／合冊 Metadata／前回合 |
| I-21 | 成本/模型 | gpt-5-mini 範例值，Owner 指定與否 missing | 成本預算/模型供應商 missing，promptfoo provider 未授權 | 【鑑定】成本框架建議：借輪子降本、檢索分層降 token；用戶預算仍 missing | missing；OMOC 模板／SEM8 CR-OPEN／前回合 |
| I-22 | 用戶本回合意圖 | — | — | 整合前回合鑑定，產出意圖總表+研究報告；產物全落 StoryForge_Workspace；JIT+HARNESS+LOOP+動態 DAG 審查修補自驗收後結案 | explicit；本回合用戶原話 |

| I-23 | 版權/安全/資料治理 | OpenClaw 安全邊界、secret-scan，不當 hostile multi-tenant 邊界 | external content=DATA-only、secrets/PII 遮罩、禁假裝已執行、AGPL 不嵌入 | 【合冊】DOC-17 整冊：來源衛生、PII/secrets、Prompt Injection/Memory Poisoning、版權/權利鏈/AI 揭露、工具最小權限/人類覆核/回滾 | explicit；OMOC Support 裁決／SSOT §15.2／合冊 DOC-17 |

## 三期演進判讀

1. **意圖主線未變，載體三遷**：治理先行、證據閘門、作者控制權、借輪子不自造——三期一致。載體從 OpenCode 藍圖→GPTs KnowledgePack→專業技術文檔合冊→（本回合）Muse PROFILE，每次遷移都是宿主約束驅動的蒸餾，而非意圖改變。
2. **最大飄移是手段變主體**：原始期文檔是施工藍圖，中期變 SSOT/Knowledge 編譯，最新期文檔治理本身成最大主題群、生產承諾消失。用戶本回合要求掛載實際使用，是把意圖拉回原始期的「可施工/可使用」，與合冊拒 runtime 存在張力，須以「profile=組裝層非 runtime 平台」明示邊界。
3. **護城河主張三期收窄**：原始期靠 15CA+SEM8 架構，中期靠 CEF 樣本庫私有編譯，最新期經外部交叉比對後只剩回測驗證過的指標+EvalOps 治理閉環，且待證。
4. **恆定 missing**：動機敘事、商業模式、目標客群/讀者畫像、成本預算、Owner 個人寫作產出目標——三期皆未明說，任何下游規劃不得補寫為既定意圖，須向用戶確認或標假設。
