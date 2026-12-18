# Exec Plan（輕薄版）
Goal 管「為什麼/完成定義」，本檔管「怎麼做/順序」，不重複約束。
1. AMBP：四PACK+dag+bundle，自檢修補後凍結。
2. 實作：PROFILE + router/cef/promise/evalops 四 skill + plugin 雙 manifest + STACK lock。
3. 驗證：tests 全跑 → fresh 審查 → RCA 修補 → 回歸 → 驗收（TEST_ENV_ONLY）。
4. 交付：歸檔 StoryForge_Workspace；公開 repo shw097-team/StoryForge 推送（憑證不入 repo）。
最小自建：蒸餾內容、判準、驗證集、schema、作者閘門；其餘復用外部原生（見 docs/05）。
