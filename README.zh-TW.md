# delusional-prompts

> **你的 prompt 應該帶點「異想天開」的野心。**

`delusional-prompts` 是一個 Agent Skill，先讓 Agent **跳脫預設思維**，再要求它**拿出證明**。它會找出「理所當然的答案」背後的假設，建構出這些假設不成立的競爭方案，最後用不可作弊的驗證迴圈檢驗存活下來的那一個。

[English README](README.md)

## v0.3 核心哲學

Agent 的第一個想法是最常見的答案，不是最好的答案。叫它「大膽一點」，只會得到同一個點子的加大音量版。Lauren Tan（`@poteto`）廣為流傳的四個 prompt（*加速 100 倍*、*安全砍半程式碼*、*把修過的 bug 轉成 property test*、*形式化證明隱含不變量*）之所以有效，是因為每一個都讓某個預設假設站不住腳。這個 skill 把這種效果變成可重複的程序：

1. **隔離預設答案** — 先寫下最直覺的解法，當作「對照組（Control）」。其他方案必須贏過它。
2. **分清定律與習慣** — 每個假設都標成 `LAW`（定律）、`CONTRACT`（契約）或 `HABIT`（習慣）。突破來自刪掉習慣；野心的大小來自與真實下限的實測差距，不是隨口喊的整數。
3. **分岔出不同世界，再用證據淘汰** — 至少建構 3 個方案，各自打破*不同*的假設，再用最便宜的方式嘗試推翻。「看起來很怪」不是淘汰的理由，數據才是。
4. **證明存活者** — 動手前鎖定三件式 Oracle，一次一個押注；卡住時去質疑失敗押注共享的假設，而不是更用力地微調。

| | 保守漸進式 Prompt | `delusional-prompts`（v0.3） |
|---|---|---|
| 第一個想法 | 直接變成計畫 | 變成必須被打敗的對照組 |
| 限制條件 | 照單全收 | 附證據標成 `LAW` / `CONTRACT` / `HABIT` |
| 野心大小 | 保守，或隨口喊「10 倍」 | 由與真實下限的差距推導 |
| 替代方案 | 同一個點子的變體 | 3 個以上，各自打破不同假設 |
| 卡住時 | 更用力微調，或放棄 | 往上爬一次：打破失敗押注共享的假設 |
| 爆炸半徑 | 範圍模糊 | 想得寬、改得窄（預設 `L1`） |
| 驗證時機 | 修改後才補 | 修改**之前**鎖定 **3-Part Hard Oracle** |
| 收尾 | 默默停在微幅改善 | 計分卡寫明剩餘差距，以及是什麼擋住了它 |

## 六階段引擎運作流程

```mermaid
flowchart LR
    A["1. 錨定現實"] --> B["2. 揭露框架"]
    B --> C["3. 分岔與淘汰"]
    C -->|只要思考| T["方向＋證據"]
    C --> D["4. 硬性 Oracle"]
    D --> E["5. 押注／回退"]
    E -->|連 2 次低收益：往上爬一次| C
    E -->|達標或停損| F["6. 稽核與誠實上限"]
```

1. **錨定現實** — 量測真實入口、保留未提交的改動，並記錄既有失敗，之後只以變化量（delta）判斷。
2. **揭露框架** — 填寫**框架卡（Frame Card）**：`對照組 | 真正的任務 | 假設清單 | 下限與差距`。
3. **分岔出競爭方案，再淘汰** — 每個方案都要寫明打破什麼假設、什麼必須為真，以及最便宜的推翻方式。如果你只要方向，流程到此結束，不改任何程式碼。
4. **三件式硬性 Oracle（動手修改前）** — 鎖定真實入口上的客觀檢查、必須保留的契約，以及明確的反作弊規則。主觀目標會先轉譯成可量測的目標。
5. **押注、回退或往上爬** — 一次一張**假設卡**、一項結構性押注。只有事先宣告並設好檢查點的「低谷（valley）」才允許暫時退步。連續 2 次低收益時，從它們共享的假設重新分岔一次。
6. **稽核與誠實上限** — 檢查是否作弊、確認新測試真的會失敗、刪除前驗證可達性，最後交付**計分卡**；若天花板由某個契約造成，也會寫出放寬它能換到什麼。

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

你**不需要**特地輸入 `$delusional-prompts` 或背誦特定關鍵字（當然明確指名也完全有效）。無論是英文或繁體中文，只要自然提出數量級加速、大規模安全瘦身、把過去錯誤轉成 property test、消滅測試閃斷、強化崩潰與重試冪等性、在編譯期消除非法狀態、證明系統不變量，或其他具明確量化指標的高野心工程目標，系統都會自動匹配並啟動此引擎。卡關、或想要一個根本不同的做法時也會觸發；如果你只要方向，它會停在思考階段，不改任何程式碼。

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

- **搭配 `up-to-you`**：職責清楚正交——`up-to-you` 負責**決策授權原則**（自行拍板 `L1` 範圍、branch 名稱、原生驗證工具，並將關鍵選擇寫進 `## Decisions made`），`delusional-prompts` 負責**破框與驗證契約**（假設盤點、Oracle 先行、反作弊、停損機制與授權高風險閘門）。單純說「你決定 / up to you」絕不會誤觸發 `delusional-prompts`。
- **搭配 `/swarm`**：在 `L1` 範圍維持單一 Agent 以節省 token；擴大到 `L2`/`L3` 時可配合 `/swarm` 發揮三種高槓桿模式：
  1. **作者／驗證者隔離（Author / Verifier Isolation）** — 由獨立的 verifier 鎖定並看守等價性 Oracle、可達性檢查或反例 fuzz，避免作者自行放寬驗證。
  2. **隔離式分岔（Isolated World Forking）** — 讓看不到預設答案、也看不到彼此的 Agent 各自提出方案，避免全部收斂到同一個點子。
  3. **平行假設競速／分片挖掘（Parallel Racing / Sharding）** — 在 `workspace: "share"` worktree 中同時測試多個第一性原理方案並以同一份凍結基準評分，或平行處理多類 bug／不變量邊界。

## 使用範例

直接用自然語言描述高上限工程目標，或明確呼叫 `$delusional-prompts`（支援英文與繁體中文）：

```text
我們的發票匯出 API 目前 p95 要 12 秒。請從第一性原理重設計瓶頸讓它加速 100 倍——先對真實入口做 profiling、確保輸出與副作用完全等價，並給出前後數據或實測物理下限。
```

```text
這個同步機制我們調了三次還是很脆弱。換個思路：我們到底被哪些假設困住？拿掉它們之後設計會長怎樣？先不要寫程式。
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
- **先往上爬一次，再誠實停手**：連續 2 次低收益時，從它們共享的假設重新分岔一次；驗證環境連敗 2 次，或重新分岔後又連 2 次低收益，就停損，碰觸物理、I/O 或必要領域複雜度下限時如實呈現瓶頸。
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
├── reframing.md
├── oracle-design.md
└── examples.md
evals/
├── README.md
└── cases.yaml
scripts/
└── check_skill.py
```

根目錄的 `SKILL.md` 是精簡的通用核心引擎（`<= 180` 行）。找出並打破假設的技巧放在 [references/reframing.md](references/reframing.md)，各類問題的不可作弊 Oracle 設計手冊放在 [references/oracle-design.md](references/oracle-design.md)，正反對照代表案例放在 [references/examples.md](references/examples.md)，皆由 Agent 按需讀取。

## 驗證

執行無外部相依套件的驗證腳本：

```bash
python3 scripts/check_skill.py
```

`check_skill.py` 會檢查 `SKILL.md` 行數上限（`<= 180`）、`description` 字數上限（`<= 900`）、`agents/openai.yaml` 欄位（含 `short_description <= 64` 字元）、`references/reframing.md`、`references/oracle-design.md` 與 `references/examples.md` 存在且連結有效，以及 `evals/cases.yaml` 非空。

GitHub Actions 會執行 Skills CLI discovery，並分別測試 project scope 與 global scope 的 Codex 安裝（驗證 `references/reframing.md`、`references/oracle-design.md` 與 `references/examples.md`）。Global 測試會明確驗證 `$HOME/.agents/skills`，並拒絕舊的 `$HOME/.codex/skills` 路徑。

## 貢獻

歡迎提交能強化六階段通用引擎、補強三件式 Oracle 與反作弊稽核、或優化自然觸發與負向邊界的改進（同時保持 `SKILL.md` 核心精簡）。任何觸發或行為調整請同步更新 `evals/cases.yaml` 的正負向測試案例並通過 `python3 scripts/check_skill.py`。細節請見 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 靈感來源

靈感來自 Lauren Tan（`@poteto`）關於「delusional prompts」的分享——揭示將看似異想天開的工程目標與嚴格驗證迴圈結合，正是讓 Agent 跳脫保守局部最佳解的關鍵機制。

## 授權

MIT © 2026 Rufus Hsu
