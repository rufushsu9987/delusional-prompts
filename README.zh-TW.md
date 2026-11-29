# delusional-prompts

> **你的 prompt 應該帶點「異想天開」的野心。**

`delusional-prompts` 是一個專為高槓桿、數量級工程突破設計的 Agent Skill，要求 Agent 以嚴格且快速的自動化驗證迴圈作為後盾，執行一般保守 prompt 不敢觸碰的大幅重構。

平常的 prompt 要求溫和修改，Agent 往往只會在既有架構上小修小補（困在 local minima）。當你提出看似「不切實際」的目標——把系統加速 100 倍、安全砍掉一半程式碼、把修過的 bug 全部轉成 property test，或對系統隱含不變量進行形式化證明與反例獵殺——Agent 才被迫退後一步，重新檢視演算法、抽象層與驗證邊界：

> **沒有驗證護欄的狂想只會帶來魯莽重寫；有客觀自動化驗證迴圈撐腰的狂想，才能打破局部最佳解。**

[English README](README.md)

## 為什麼需要 delusional-prompts

保守漸進式的 prompt 容易讓 Agent 沿著既有設計打補丁。把目標拉高到數量級突破後，靠微調已經不可能達標，Agent 必須先建立量測基準、尋找真正的結構性瓶頸，同時被反作弊護欄限制，確保每一分進步都真實可驗證。

| | 保守漸進式 Prompt | `delusional-prompts` |
|---|---|---|
| 主要目標 | 安全、局部的小幅修正 | 數量級的架構與結構突破 |
| 驗證時機 | 修改後才補跑或臨時檢查 | 修改程式碼**之前**先建好驗證迴圈 |
| 改動尺度 | 在既有抽象層內修補 | 重新思考複雜度、資料流與系統邊界 |
| 品質標準 | 通過既有 smoke test | Equivalence oracle、property test 或形式化證明 |
| 指標紀律 | 容易在邊界條件或覆蓋率打折 | 嚴格反作弊護欄：不可刪測試、不可 code-golfing |
| 遇到物理上限 | 默默停在微幅改善 | 誠實交代測量到的瓶頸與實際達成的最大驗證成果 |

## 運作流程

```mermaid
flowchart LR
    A["高野心目標"] --> B["先建構驗證迴圈"]
    B --> C["探索與大膽改寫"]
    C --> D["自動驗證"]
    D -->|失敗或仍有空間| C
    D -->|驗證通過或觸及物理上限| E["誠實數據與稽核紀錄"]
```

在動到任何正式程式碼前，Agent 會先在獨立 branch 或 worktree 建立客觀且快速的驗證基準。後續每次改寫或精簡都必須持續通過這套驗證，並在結束時交出實測前後數據、追蹤表或完整不變量帳本。

## 四種工程模式

### 1. `100x` — 把這個加速 100 倍（Make This 100x Faster）

1. 建立可重現、確定性的 benchmark（固定輸入與 seed、p50/p95 延遲、吞吐量、記憶體配置）。
2. 先做 profiling，找出 90% 以上執行時間或記憶體真正消耗在哪裡。
3. 挑戰演算法複雜度、資料結構、I/O 來回、N+1 查詢、序列化、鎖競爭、批次／串流邊界、快取與執行期邊界——不滿足於微調。
4. 每一步都用 reference oracle 與完整測試驗證輸出等價性。
5. 產出前後對比 benchmark 表、加速倍數、移除的根本瓶頸；若觸及物理或架構極限，誠實報告上限。

### 2. `half` — 安全砍半程式碼（Delete Half the Codebase Without Breaking Anything）

1. 先記錄測試／建置／型別檢查狀態、檔案數、各模組非測試 LOC 與公開契約（API、CLI 參數、schema、外部呼叫端）。
2. 砍除結構性膨脹：dead code、已退役 feature flag、只用一次的過度抽象、pass-through 包裝層、重複層，以及可用標準函式庫或既有依賴取代的自製工具。
3. 絕不為了湊行數而刪除測試、弱化斷言或寫出難以閱讀的 code-golfing。
4. 拆成內聚的步驟與 commit 逐步精簡，每步都執行完整測試與型別檢查。
5. 交付精簡前後的 LOC、檔案數、依賴差異與實測通過的測試輸出。

### 3. `bug-props` — 把修過的 Bug 全部轉成 Property Test

1. 挖掘 git 歷史中修 bug、regression、crash、panic、race 的 commit 與關聯 issue，依底層失敗類型分群（roundtrip 解析、冪等性、狀態轉換、排序／單調性、邊界輸入、並發與重試、權限隔離）。
2. 將單點回歸測試泛化成通用 property test，使用專案原生的框架（`fast-check`、`hypothesis`、`proptest`、`quickcheck`、`rapid`、Go fuzz／property check）。
3. 確認每個 property 在錯誤行為上真的抓得到問題（必要時以 mutation 或對照輸入驗證），確保 CI 執行快速且具備可重現的 shrinking。
4. 交付追蹤表（`Commit / Bug 類型 -> Property 不變量 -> 測試檔案 -> 驗證結果`）。

### 4. `invariants` — 找出所有隱含不變量，形式化證明或找出反例

1. 盤點散落在型別、斷言、狀態機、資料庫約束、鎖、重試／快取邏輯與 API 邊界的隱含不變量。
2. 依性質選用最強驗證手段：
   - **形式化／靜態證明**：型別層編碼、Z3/SMT、TLA+、Lean、Kani/CBMC、Alloy 或窮舉 bounded model checking。
   - **反例獵殺**：Stateful property testing、fuzzing、並發交錯測試、對抗式邊界產生器。
3. 為每條不變量給出明確裁決：**Proven（已證明）**、**Counterexample found（找到反例，含最小失敗重現序列與修法）** 或 **Guarded assumption（受保護假設，說明範圍限制並補上執行期斷言或 property test）**。
4. 交付完整不變量帳本（`不變量 | 位置 | 裁決 | 證據／修正方案`）。

## 不可妥協的護欄

- **先驗證，再動手**：沒有建立可重現 benchmark、oracle 測試、型別檢查或模型檢查器前，不修改正式程式碼。
- **隔離高風險大改**：大膽重寫與大規模刪減應在獨立 branch 或 worktree 進行，確保每步都可審查、可回退。
- **絕不操弄指標**：不可透過刪除測試、放寬斷言、關掉型別檢查、跳過邊界情況或壓縮可讀性來達成目標數字。
- **誠實回報物理與架構上限**：若 100 倍加速或 50% 刪減撞到 I/O、演算法下界或必要業務複雜度，清楚呈現實測瓶頸與目前驗證可達的最佳成果。
- **守住授權邊界**：遇到未授權的不可逆資料刪除、外部發布、正式部署或憑證操作時，先停下來詢問。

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

若直接針對 `agy` CLI 安裝，也可使用 `--agent antigravity-cli`（安裝至 `$HOME/.gemini/config/skills/delusional-prompts`）。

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

## 使用範例

```text
使用 delusional-prompts 的 100x 模式優化這個索引管線。先建立可重現 benchmark 與等價性驗證，找出真正耗時瓶頸，再改寫架構並回報實測加速倍數或物理上限。
```

```text
使用 delusional-prompts 安全砍半這個專案的程式碼。在不破壞任何公開 API、CLI 參數與測試的前提下移除結構性冗餘，禁止刪測試或 code-golfing。
```

```text
Use $delusional-prompts in bug-props mode: mine our git fix history, group regressions by failure class, convert them into property tests, and verify detection power.
```

```text
使用 delusional-prompts 的 invariants 模式盤點這個帳務與狀態機模組的隱含不變量，對每條給出形式化證明、最小反例或受保護假設的明確裁決。
```

## Repository 結構

```text
SKILL.md
agents/
└── openai.yaml
references/
├── modes-playbook.md
└── examples.md
evals/
├── README.md
└── cases.yaml
scripts/
└── check_skill.py
```

根目錄的 `SKILL.md` 是唯一入口；各語言與工具的執行手冊及正反對照範例放在 `references/`，由 Agent 按需讀取。

## 驗證

```bash
python3 scripts/check_skill.py
```

GitHub Actions 會執行 Skills CLI discovery，並分別測試 project scope 與 global scope 的 Codex 安裝。Global 測試會明確驗證 `$HOME/.agents/skills`，並拒絕舊的 `$HOME/.codex/skills` 路徑。

## 貢獻與授權

歡迎提交能強化架構突破力、驗證紀律或反作弊案例的改進；行為調整請同步更新 `evals/cases.yaml` 並通過 `python3 scripts/check_skill.py`。細節請見 [CONTRIBUTING.md](CONTRIBUTING.md)。

MIT © 2026 Rufus Hsu
