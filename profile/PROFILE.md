# StoryForge PROFILE

## 定義
PROFILE 是組裝層：router skill + 三聚焦 skill（CEF/Promise/EvalOps）+ 狀態檔真相源 + 外部執行/檢索/評估層的接線與閘門紀律。它不是 runtime 平台、不自建 orchestrator/狀態機/檢索引擎/評估 harness/產文管線；機制復用宿主原生能力（skills/subagent/hooks/permissions），執行復用外部開源層（oh-story/drama-skills 類），判準與真相源自建。

## 載入順序
1. `skills/storyforge-router`：入口路由與紀律（常駐薄層）。
2. 依路由按需載入 `storyforge-cef` / `storyforge-promise` / `storyforge-evalops`（漸進揭露，不全量預載）。
3. 狀態檔（canonical schema：角色/世界/時間線/承諾清單）與參考資料經檢索層按需取用。
4. 外部執行層產出回收後，過對應閘門再呈作者 Human Gate。

## 邊界
- profile≠runtime：本 profile 只定義組裝、路由、閘門與真相源；執行由宿主與外部層提供。
- AI 無最終作者權；概念、大綱、定稿、發布皆作者裁決。
- fail-closed：缺輸入/缺證據停在閘門明說，不捏造、不單一爆款分數、sample 不冒充 live。
- 效度誠實：CEF/Promise/EvalOps 指標待回測驗證，輸出標設計判準。
- 授權紅線：AGPL/GPL/非商用權重僅參考；公開發布前改名與商標檢索；外部 skill pin 版、逐檔審查、拒 binary。
- missing 不補寫：動機/商業/客群/預算/平台題材未明說時詢問或明標假設。

## 組成清單
- skills/storyforge-router、storyforge-cef、storyforge-promise、storyforge-evalops
- 狀態檔 schema 與模板（templates/）
- 外部層接線與 pin 版清單（stack/）
- 評估與回歸集（evals/、tests/）
