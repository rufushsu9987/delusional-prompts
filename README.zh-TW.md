# delusional-prompts

> **你的 prompt 應該帶點「異想天開」的野心。**

`delusional-prompts` 是一個以 Agent Skill 形式封裝的**通用高上限工程引擎（Universal High-Ceiling Engineering Engine）**，專為打破保守局部最佳解（local minima）而設計，讓 Agent 在不可作弊的自動化驗證迴圈護航下，執行一般保守 prompt 不敢觸碰的數量級工程突破。

[English README](README.md)

## v0.2 核心哲學

Lauren Tan（`@poteto`）廣為流傳的四個經典 prompt（*加速 100 倍*、*安全砍半程式碼*、*把修過的 bug 轉成 property test*、*形式化證明隱含不變量*），其實**只是同一套通用工程迴圈的四個代表性案例**，而不是封閉的四種固定選單：

1. **跳脫保守局部最佳解重新框定目標（Reframe）** — 溫和的 prompt 只會讓 Agent 沿著既有抽象層小修小補；把目標拉高到第一性原理的極限突破，才被迫重新檢視演算法複雜度、系統架構、信任邊界與失敗模型。
2. **動手前先鎖定不可作弊的三件式驗證 Oracle** — 沒有驗證護欄的狂想只會帶來魯莽重寫；把大膽目標與快速、客觀的硬性 Oracle（`可量測指標／檢查 + 不可破壞的契約 + 明確反作弊規則`）綁定，才能安全打破局部最佳解。
3. **一次一個第一性原理押注，搭配即時回退與停損** — 預設鎖定單一 `L1` 範圍，先寫下簡潔的 Baseline + 假設卡（Hypothesis Card），每次只做一項結構性押注、失敗立即回退，並在收益遞減或驗證受阻時果斷停損。
4. **誠實報告實測數據或真實天花板** — 完成前執行反作弊與現實稽核，最後交付可重現的 **PR 計分卡（PR Scorecard）**，清楚交代實測成果或量測到的架構／物理／領域下限。

| | 保守漸進式 Prompt | `delusional-prompts`（v0.2 通用引擎） |
|---|---|---|
| 主要目標 | 在既有架構層內做安全小修補 | 以第一性原理突破局部最佳解 |
| 預設爆炸半徑 | 範圍模糊或一次改全專案 | 預設鎖定單一 `L1` 熱路徑／模組（`L2`/`L3` 需明確授權） |
| 驗證時機 | 修改後才補跑或臨時檢查 | 修改程式碼**之前**先鎖定 **3-Part Hard Oracle** |
| 疊代紀律 | 同時改多個檔案、靠猜測調整 | 每次只押注一張假設卡，失敗即刻回退並設兩次停損 |
| 品質與反作弊 | 容易被刪測試、toy benchmark 騙過 | 現實稽核：真實入口實測、Chesterton's Fence、mutant 驗證 |
| 遇到極限時 | 默默停在微幅改善 | 誠實分析瓶頸並交付可重現的 **PR 計分卡** |

## 六階段通用引擎運作流程

```mermaid
flowchart LR
    A["1. 鎖定範圍 L1"] --> B["2. 破框重訂目標"]
    B --> C["3. 鎖定三件式硬性 Oracle"]
    C --> D["4. 單點押注與回退迴圈"]
    D -->|未達標或仍有空間| D
    D -->|達標或觸發停損| E["5. 反作弊現實稽核"]
    E --> F["6. PR 計分卡／誠實上限"]
```

1. **鎖定範圍 `L1`（Anchor Reality）** — 預設只針對單一熱路徑、模組或契約（`L1`）；除非明確授權，才擴大至子系統（`L2`）或全專案（`L3`）。動手前先檢查 `git status`、妥善保留未提交的髒工作區（dirty WIP）、優先在獨立 branch 或 worktree 隔離改動，並記錄既有失敗項目以「變化量（delta）」判斷勝負。
2. **破框重訂目標（Delusional Reframe）** — 先點出「保守微調陷阱」，再把需求重新框定成靠小修小補絕對做不到的高上限目標（如 10x–100x 延遲／CI 加速、50% 結構精簡、零容錯／編譯期防呆，或對抗式反例獵殺）。
3. **鎖定三件式硬性 Oracle（動手修改前）** — 明確鎖定：
   - **(a) 客觀自動化指標／檢查**：綁定在真實系統入口或最終產物；
   - **(b) 保留契約**：輸出格式、排序、錯誤語意、副作用、動態呼叫端、權限／租戶／交易邊界；
   - **(c) 明確反作弊規則**：禁止刪減或放寬測試、停用型別檢查、用假 mock 充數或 code-golfing。
   無法轉化為客觀 Oracle 的純主觀目標，會縮小成可量化子目標或誠實婉拒。
4. **單點押注與回退迴圈（Single-Bet Loop & Revert）** — 先寫出 5 行**假設卡**（`基準數據 | 主要瓶頸 @ file:line | 第一性原理押注 | 理論下限 | 停損條件`），每次只測試**一項**結構性押注並跑快速針對性驗證；若失敗或退步立即回退，若驗證環境連敗 2 次或連 2 次押注收益過低即觸發**停損（Stop-Loss）**。
5. **反作弊現實稽核（Anti-Gaming Audit）** — 跑完整前後 delta 驗證與現實檢查：效能優化必須拆開冷啟動與穩態並標註各階段耗時（`cold_start / io / serialize / cpu / alloc`）；刪程式碼前必須跨 `.github/`、Docker/k8s/cron、腳本與動態 import 做 Chesterton's Fence 可達性檢查；property test 必須先確認在人為還原或注入錯誤時真的抓得到反例；不變量證明須區分「程式碼級證明（`Proven in code`）」與「抽象模型證明（`Proven abstract model only`）」。
6. **PR 計分卡／誠實上限（PR Scorecard / Honest Ceiling）** — 交付精簡、可直接貼上 PR 的計分卡（`影響範圍`、`重訂目標`、`前後對比`、`Oracle 與重現指令`、`保留契約`、`實測上限與權衡`）。

## 代表性實例對照

同一套六階段通用引擎，不只涵蓋經典的 `@poteto` 四問，也適用於各種日常可量化的高槓桿工程難題：

| 工程目標 | 保守微調陷阱 | 高上限重框（Delusional Reframe） | 鎖定的三件式硬性 Oracle | 關鍵反作弊護欄 |
|---|---|---|---|---|
| **延遲／吞吐／冷啟動（`100x`）** | 微調迴圈或只對熱函式加 cache | 用 O(N) 演算法、批次化、串流或消除冷啟動達**端到端 100 倍加速** | 真實入口 benchmark（`cold_start` + `p50/p95/p99` + RSS）+ 輸出／副作用等價驗證 | 禁用假 mock、偷改資料正規化、或刪掉驗證與錯誤處理 |
| **結構精簡（`half` 安全砍半）** | 只刪幾行未使用變數，留下四層包裝 | 不破壞任何契約與可讀性下**砍掉 50% 非測試程式碼** | 純程式碼 LOC（`tokei` Code 欄）+ 完整建置／型別／測試 + 公開契約與動態可達清單 | 跨 CI／Docker／腳本／動態 import 做 Chesterton's Fence 檢查；禁刪測試與 code-golf |
| **回歸類型防護（`bug-props`）** | 一個 issue 只補一筆寫死的回歸測試 | 把**所有修過的 bug 類型**泛化成具 shrinking 的 property test | 挖掘 git 修復類型（歷史太淺則改採針對性變異合成）+ 原生 property 測試（`<= 2s/prop`） | 暫時還原修復或注入單行 bug 確認真的抓得到失敗 |
| **隱含不變量（`invariants`）** | 光靠人工看 code 與幾支單元測試就說安全 | 對所有狀態機、帳務與邊界做**形式化證明或反例獵殺** | 原生優先證明階梯（型別／DB 約束 -> 狀態交錯 fuzz -> 必要時 SMT/TLA+）+ 裁決帳本 | 單元測試不可宣稱 `Proven`；嚴格區分程式碼證明與抽象模型證明 |
| **慢且不穩定的建置與 CI 迴圈** | 加 `sleep()` 硬等或用 `--runInBand` 改串行 | 讓建置與測試**快 10 倍，且平行亂序連跑 10 次零失敗** | 冷／熱 build+typecheck+test 計時 + 連續 10 次平行與隨機排序執行（`0` 失敗） | 測試數量不可少於基準；`0` 新增 skip、`sleep` 補丁或弱化斷言 |
| **重試與崩潰冪等性** | 只寫 `try { retry(3) }` 反而把重複寫入放大三倍 | **在任意 I/O 斷點崩潰、依賴全掛且事件重送兩次，保證零損毀** | 確定性故障注入＋重播驗證（重複／亂序／429／500／寫入中斷／租約過期） | 斷言真實儲存／狀態層 `0` 重複寫入、`0` 半截檔案、`0` 卡死 `IN_PROGRESS` |
| **編譯期消除非法狀態** | 到處補 `foo?.bar ?? ""` 和 `as Foo` 強轉 | **讓非法領域狀態與未驗證外部資料在編譯期就無法表示** | 最嚴格原生型別檢查 + 反向編譯測試（`@ts-expect-error` / `compile_fail`）+ 邊界 fuzz | `0` 新增 `any` / `@ts-ignore` / `# type: ignore`；邊界解碼器拒絕畸形輸入 |
| **自訂可量化目標** | 含糊地「整理一下 image／bundle／腳本」 | **Docker image 壓到 `< 80 MB`**、CLI 冷啟動 `< 50 ms`、零鎖表遷移 | 動手前先建立自訂三件式 Oracle（客觀指標 + 保留契約 + 反作弊規則） | 缺少客觀 Oracle 的純主觀目標（如「讓架構更優雅」）直接縮小或拒絕 |

## 自然語言自動觸發與邊界

### 不必記住咒語，自然描述即可觸發

你**不需要**特地輸入 `$delusional-prompts` 或背誦特定關鍵字（當然明確指名也完全有效）。無論是英文或繁體中文，只要自然提出數量級加速、大規模安全瘦身、把過去錯誤轉成 property test、消滅測試閃斷、強化崩潰與重試冪等性、在編譯期消除非法狀態、證明系統不變量，或其他具明確量化指標的高野心工程目標，系統都會自動匹配並啟動此引擎。

### 負向邊界（什麼時候不會介入）

`delusional-prompts` 刻意設計了嚴格的負向隔離邊界，確保日常開發不被重型流程干擾：

- **小型功能、一般 PR 與純外觀調整** — 直接完成，不啟動高上限工程引擎。
- **單一日常 bug 修復**（`oma-debug`）— 修好明確單點缺陷維持一般除錯流程。
- **純可讀性重構**（`oma-refactor`）— 單純重新命名、拆小函式或整理格式不屬於本引擎範圍。
- **前端 Core Web Vitals／Lighthouse 調校**（`web-perf`）— 瀏覽器 LCP/INP/CLS 效能歸 `web-perf` 處理。
- **資安威脅建模與弱點掃描**（`security-threat-model`、`security-best-practices`、`oma-deepsec`）— AppSec 文件與掃描交由對應資安 Skill。
- **唯讀 QA 審查**（`oma-qa`）與**單純授權委派**（`up-to-you`）。

平常寫程式過程中，Agent 絕不會擅自把一般任務劫持成大規模重寫——最多在任務完成後附上一行 **「10x Opportunity」** 建議，交由你決定是否另外開一條 `L1` branch 處理。

## 與其他工作流組合使用

- **搭配 `up-to-you`**：職責清楚正交——`up-to-you` 負責**決策授權原則**（自行拍板 `L1` 範圍、branch 名稱、原生驗證工具，並將關鍵選擇寫進 `## Decisions made`），`delusional-prompts` 負責**工程驗證契約**（Oracle 先行、反作弊、停損機制與授權高風險閘門）。單純說「你決定 / up to you」絕不會誤觸發 `delusional-prompts`。
- **搭配 `/swarm`**：在 `L1` 範圍維持單一 Agent 以節省 token；擴大到 `L2`/`L3` 時可配合 `/swarm` 發揮兩種高槓桿模式：
  1. **作者／驗證者隔離（Author / Verifier Isolation）** — 由獨立的 verifier 鎖定並看守等價性 Oracle、可達性檢查或反例 fuzz，避免作者自行放寬驗證。
  2. **平行假設競速／分片挖掘（Parallel Racing / Sharding）** — 在 `workspace: "share"` worktree 中同時測試多個第一性原理方案並以同一份凍結基準評分，或平行處理多類 bug／不變量邊界。

## 使用範例

直接用自然語言描述高上限工程目標，或明確呼叫 `$delusional-prompts`（支援英文與繁體中文）：

```text
我們的發票匯出 API 目前 p95 要 12 秒。請從第一性原理重設計瓶頸讓它加速 100 倍——先對真實入口做 profiling、確保輸出與副作用完全等價，並給出前後數據或實測物理下限。
```

```text
Our full test suite takes 4 minutes and flakes randomly in CI. Make the build and test loop 10x faster with zero flakiness across 10 consecutive parallel shuffled runs without skipping or weakening any assertions.
```

```text
強化結帳 worker 的容錯：假設在任意 I/O 邊界當機、外部依賴逾時且每個 webhook 都被重送兩次，保證零重複扣款與零卡死狀態，並用確定性的故障注入重播測試證明。
```

```text
把這個帳務模組的過度抽象層與死路徑大幅瘦身，在保留所有公開 API 契約、動態呼叫點與嚴格型別檢查的前提下安全精簡，並附上純程式碼行數前後對比。
```

```text
把這個 repo 過去修過的 bug 類型全部轉成 property test，並在暫時還原錯誤的對照中驗證每個測試真的抓得到反例，最後交付完整追蹤表。
```

```text
Use $delusional-prompts to shrink our production Docker image below 80 MB while keeping every healthcheck, native extension, and runtime command working identically.
```

## 不可妥協的護欄

- **先驗證，再動手**：在改動任何正式程式碼前，先鎖定可重現的三件式硬性 Oracle（客觀指標、保留契約、反作弊規則）。
- **安全隔離並保護未提交改動**：預設鎖定 `L1` 範圍，開 branch/worktree 前先檢查 `git status` 保留既有 dirty WIP，並以基準 delta 評量結果。
- **絕不操弄指標**：禁止刪測試或弱化斷言、禁止加 `any`／`@ts-ignore`／`# type: ignore`、禁用 toy mock 假造加速、不可略過 Chesterton's Fence 可達性確認、禁止空洞恆真 property test 與 code-golfing。
- **果斷停損並誠實回報上限**：驗證環境連敗或連續押注低收益時觸發停損，碰觸物理、I/O 或必要領域複雜度下限時如實呈現瓶頸。
- **守住授權邊界**：遇到未授權的不可逆資料刪除、drop schema、破壞公開契約、外部發布或憑證／正式環境副作用時，先停下來請示。

## 安裝

此專案採單一 Skill 結構，`SKILL.md` 直接放在 repository 根目錄，讓 Skills CLI 能立即辨識，不需要再掃描巢狀目錄。

### 新版 Codex Skill 路徑

目前 Codex 會從 `.agents/skills` 載入本機 Skill，不是 `.codex/skills`：

| 範圍 | Codex 路徑 |
|---|---|
| Repository | `$REPO_ROOT/.agents/skills/<skill>/SKILL.md` |
| 使用者／全域 | `$HOME/.agents/skills/<skill>/SKILL.md` |
| 系統管理員 | `/etc/codex/skills/<skill>/SKILL.md` |

`$HOME/.codex/config.toml` 仍是 Codex 設定檔，但 `$HOME/.codex/skills` 已不是目前的使用者 Skill 掃描路徑。可參考 [Codex 官方 Skills 文件](https://developers.openai.com/codex/build-skills)。

### Orca 同時使用 Codex 與 Claude Code

Orca 會執行你選擇的 Agent CLI。建議全域安裝到 Codex 與 Claude Code，讓所有 Orca worktree 都能使用：

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent codex \
  --agent claude-code \
  --yes \
  --copy
```

### 只安裝到 Codex

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent codex \
  --yes \
  --copy
```

### 只安裝到 Claude Code

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent claude-code \
  --yes \
  --copy
```

### Antigravity (`agy`)

```bash
npx -y skills@latest add rufushsu9987/delusional-prompts \
  --skill delusional-prompts \
  --global \
  --agent antigravity \
  --yes \
  --copy
```

`--agent antigravity` 會直接安裝到 `$HOME/.gemini/config/skills/delusional-prompts`，同時適用於 Antigravity 與 `agy` CLI。

只想安裝到目前 repository 時，請在 repository 根目錄執行並移除 `--global`（project scope 下 Codex 與 Antigravity 都會讀取 `.agents/skills/delusional-prompts/SKILL.md`）。`npx -y` 與 `--yes` 會略過 npm 與 Skills CLI 的互動確認；`--copy` 可避免管理工作區中的 symlink 相容問題。

驗證全域安裝：

```bash
npx -y skills@latest list --global

test -f "$HOME/.agents/skills/delusional-prompts/SKILL.md" \
  && echo "Codex：已安裝於 $HOME/.agents/skills/delusional-prompts"

test -f "$HOME/.claude/skills/delusional-prompts/SKILL.md" \
  && echo "Claude Code：已安裝於 $HOME/.claude/skills/delusional-prompts"

test -f "$HOME/.gemini/config/skills/delusional-prompts/SKILL.md" \
  && echo "Antigravity (agy)：已安裝於 $HOME/.gemini/config/skills/delusional-prompts"
```

若使用 project scope，請在 repository 根目錄檢查 `.agents/skills/delusional-prompts/SKILL.md`。

Codex 通常會自動偵測 Skill 變更。在 Codex CLI 或 IDE extension 中執行 `/skills`，或輸入 `$delusional-prompts`，即可確認是否可用；只有未出現時才需要重新啟動 Codex。

## Repository 結構

```text
SKILL.md
agents/
└── openai.yaml
references/
├── oracle-design.md
└── examples.md
evals/
├── README.md
└── cases.yaml
scripts/
└── check_skill.py
```

根目錄的 `SKILL.md` 是精簡的通用核心引擎（`<= 180` 行）。各類問題的不可作弊 Oracle 設計手冊放在 [references/oracle-design.md](references/oracle-design.md)，正反對照代表案例放在 [references/examples.md](references/examples.md)，皆由 Agent 按需讀取。

## 驗證

執行無外部相依套件的驗證腳本：

```bash
python3 scripts/check_skill.py
```

`check_skill.py` 會檢查 `SKILL.md` 行數上限（`<= 180`）、`description` 字數上限（`<= 900`）、`agents/openai.yaml` 欄位（含 `short_description <= 64` 字元）、`references/oracle-design.md` 與 `references/examples.md` 存在且連結有效，以及 `evals/cases.yaml` 非空。

GitHub Actions 會執行 Skills CLI discovery，並分別測試 project scope 與 global scope 的 Codex 安裝（驗證 `references/oracle-design.md` 與 `references/examples.md`）。Global 測試會明確驗證 `$HOME/.agents/skills`，並拒絕舊的 `$HOME/.codex/skills` 路徑。

## 貢獻

歡迎提交能強化六階段通用引擎、補強三件式 Oracle 與反作弊稽核、或優化自然觸發與負向邊界的改進（同時保持 `SKILL.md` 核心精簡）。任何觸發或行為調整請同步更新 `evals/cases.yaml` 的正負向測試案例並通過 `python3 scripts/check_skill.py`。細節請見 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 靈感來源

靈感來自 Lauren Tan（`@poteto`）關於「delusional prompts」的分享——揭示將看似異想天開的工程目標與嚴格驗證迴圈結合，正是讓 Agent 跳脫保守局部最佳解的關鍵機制。

## 授權

MIT © 2026 Rufus Hsu
