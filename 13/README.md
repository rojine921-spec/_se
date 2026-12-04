# 第13週習題－使用 AI 和 Minilib 學習 Lean 數學證明

## 一、學習目的與Ai使用說明

本次作業主要透過 AI 輔助學習 Lean 4，並閱讀 Minilib 的數學證明程式碼，了解如何使用程式語言進行數學證明，以及電腦如何判斷一個數學命題是否已經完成證明。

## 二、什麼是 Lean？

Lean 是一種程式語言，也是一種互動式定理證明工具（Interactive Theorem Prover）。

一般程式語言主要用來執行運算及處理資料，而 Lean 除了可以撰寫程式，也可以用來表示數學命題，並檢查數學證明是否符合邏輯。

Lean 的基本概念是：

- 命題（Proposition）是一種型別。
- 證明（Proof）是符合該型別的項。
- 證明數學命題，就是建立符合該命題型別的證明。

這種觀念稱為 Curry–Howard correspondence。

## 三、什麼是 Minilib？

Minilib 是一個精簡的 Lean 數學函式庫，提供數學定義、公理及定理證明，讓學習者可以從基本的數學邏輯開始，逐步了解數學證明的過程。

這次主要學習 `Minilib/Logic.lean` 中的命題邏輯。

### 常見的 Lean 數學符號

| 符號 | 意義 |
|---|---|
| `Prop` | 數學命題 |
| `→` | 若 A 成立，則 B 成立 |
| `∧` | 而且（AND） |
| `∨` | 或者（OR） |
| `¬` | 否定（NOT） |
| `↔` | 若且唯若 |
| `∀` | 對所有對象 |
| `∃` | 存在某個對象 |
| `False` | 矛盾 |

## 四、Lean 數學證明範例

以下是參考 Minilib 的命題邏輯，經過 AI 輔助整理的學習範例。

### 範例一：證明 P → P

```lean
theorem example1 (P : Prop) : P → P := by
  intro h
  exact h
```

#### 證明什麼？

證明如果 P 成立，那麼 P 就成立。

#### 程式碼解析

1. `theorem`：宣告一個數學定理。
2. `P : Prop`：宣告 P 是一個命題。
3. `intro h`：假設 P 成立，將其證明命名為 h。
4. `exact h`：直接使用 h 完成證明。

#### 為什麼這樣就算證明完畢？

因為經過 `intro h` 之後，需要證明的目標是 P，而 h 本身就是 P 的證明。

所以不需要進行其他推導，就可以直接完成證明。

---

### 範例二：證明 AND 交換律

```lean
theorem example2 (P Q : Prop) :
    P ∧ Q → Q ∧ P := by
  intro h
  constructor
  · exact h.right
  · exact h.left
```

#### 證明什麼？

證明如果 P 和 Q 同時成立，那麼 Q 和 P 也同時成立。

#### 程式碼解析

- `intro h`：假設 P ∧ Q 成立。
- `constructor`：將 Q ∧ P 拆成兩個證明目標。
- `h.right`：取得 Q 的證明。
- `h.left`：取得 P 的證明。

#### 為什麼這樣就算證明完畢？

因為原本的假設已經包含 P 和 Q 的證明，只需要將它們交換順序即可。

當 Q 和 P 兩個目標都完成時，就證明了 Q ∧ P。

---

### 範例三：證明蘊含的遞移律

```lean
theorem example3 (P Q R : Prop)
    (h1 : P → Q)
    (h2 : Q → R) : P → R := by
  intro hp
  have hq : Q := h1 hp
  exact h2 hq
```

#### 證明什麼？

如果 P 可以推出 Q，而 Q 可以推出 R，那麼 P 就可以推出 R。

推導過程：

```text
P → Q → R
```

#### 程式碼解析

1. `h1` 表示 P 可以推出 Q。
2. `h2` 表示 Q 可以推出 R。
3. `intro hp` 假設 P 成立。
4. `have hq : Q := h1 hp` 利用 h1 推導出 Q。
5. `exact h2 hq` 利用 h2 推導出 R。

#### 為什麼這樣就算證明完畢？

因為每一個推導步驟都有已知的條件作為依據。

最後成功取得 R 的證明，因此可以證明 P → R 成立。

---

### 範例四：證明 OR 交換律

```lean
theorem example4 (P Q : Prop) :
    P ∨ Q → Q ∨ P := by
  intro h
  cases h with
  | inl hp =>
    exact Or.inr hp
  | inr hq =>
    exact Or.inl hq
```

#### 證明什麼？

如果 P 或 Q 至少有一個成立，那麼 Q 或 P 也至少有一個成立。

#### 程式碼解析

- `cases h`：將假設分成兩種情況。
- `inl hp`：P 成立。
- `inr hq`：Q 成立。
- `Or.inr hp`：證明 Q ∨ P 的右邊成立。
- `Or.inl hq`：證明 Q ∨ P 的左邊成立。

#### 為什麼這樣就算證明完畢？

因為原本的假設只有 P 成立或 Q 成立這兩種情況需要處理。

不論是哪一種情況，都可以得到 Q ∨ P，因此當兩個分支都完成時，整個證明就完成了。

---

### 範例五：使用 Minilib 證明反證法

```lean
import Minilib.Logic

theorem example5 (P : Prop)
    (h : ¬ P → False) : P := by
  cases Minilib.em P with
  | inl hp =>
    exact hp
  | inr hnp =>
    exact False.elim (h hnp)
```

#### 證明什麼？

如果假設 P 不成立會導致矛盾，那麼在經典邏輯下，P 必須成立。

#### 程式碼解析

- `Minilib.em P`：使用 Minilib 的排中律公理。
- `cases`：分成 P 成立與 ¬P 成立兩種情況。
- `exact hp`：如果 P 成立，直接完成證明。
- `h hnp`：如果 ¬P 成立，就會產生矛盾。
- `False.elim`：利用矛盾消去原理完成證明。

#### 為什麼這樣就算證明完畢？

排中律表示 P 或 ¬P 至少有一個成立。

第一種情況可以直接證明 P，第二種情況會產生矛盾，也可以透過矛盾消去原理完成目標。

因為所有情況都已經處理，所以證明完成。

這也讓我了解反證法不是直接假設答案，而是依照公理及邏輯規則進行推導。

## 五、常用的 Lean 證明指令

| 指令 | 功能 |
|---|---|
| `intro` | 引入假設 |
| `exact` | 提供符合目標的證明 |
| `apply` | 套用已知定理 |
| `have` | 建立中間證明 |
| `constructor` | 建立證明並拆分子目標 |
| `cases` | 分情況討論 |
| `rfl` | 證明定義上相等 |
| `rw` | 使用等式改寫 |
| `simp` | 簡化證明目標 |
| `induction` | 使用數學歸納法 |
| `sorry` | 暫時跳過尚未完成的證明 |

其中 `sorry` 雖然可以讓程式繼續處理，但不代表數學證明真的完成。

## 六、Lean 如何判斷證明完成？

Lean 在進行數學證明時，會將需要證明的命題設定為 Goal（目標）。

例如：

```lean
theorem test (P : Prop) : P → P := by
  intro h
  exact h
```

證明目標的變化：

```text
初始目標：
⊢ P → P

執行 intro h：
h : P
⊢ P

執行 exact h：
No goals
```

Lean 顯示 `No goals`，代表目前沒有剩餘的證明目標。

Lean 的核心（Kernel）會檢查最後建立的證明項是否符合定理的型別。

因此，在沒有使用 `sorry` 跳過證明，並接受所依賴公理的前提下，所有目標完成且通過核心檢查，就代表這個形式化數學證明成立。

## 七、安裝與執行方式

### 1. 安裝環境

- 安裝 Visual Studio Code。
- 安裝 Lean 4 擴充套件。
- 依照 Lean 官方教學安裝 Lean 工具鏈。
- 安裝 Git。

### 2. 下載 Minilib

```bash
git clone https://github.com/ccc-lean/lean-minilib.git
cd lean-minilib
lake build
```

### 3. 建立測試檔案

在專案根目錄建立 `Practice.lean`，將以下程式碼放入檔案。

```lean
import Minilib.Logic

theorem practice (P Q : Prop) :
    P ∧ Q → Q ∧ P := by
  intro h
  exact ⟨h.right, h.left⟩
```

### 4. 執行證明

```bash
lake env lean Practice.lean
```

也可以直接使用 VS Code 開啟 Lean 檔案，透過 Lean Infoview 查看每個步驟的證明目標。

## 八、AI 在 Lean 數學證明中的應用

AI 可以協助：

- 將數學命題轉換成 Lean 程式碼。
- 解釋數學證明的過程。
- 分析錯誤訊息。
- 提供不同的證明方法。
- 協助理解 Minilib 的原始碼。

但是 AI 產生的程式碼不一定正確，因此仍然需要使用 Lean 進行驗證。

AI 負責協助尋找證明方法，而 Lean 負責檢查形式化證明是否正確。

## 九、學習心得

透過這次作業，我了解到 Lean 不只是一般的程式語言，而是一個可以用來驗證數學證明的工具。

以前在學習數學時，通常是使用公式和文字進行推導，但是 Lean 會將這些推導轉換成明確的程式碼，讓電腦可以檢查每一個步驟是否符合邏輯。

一開始看到 `intro`、`exact`、`constructor` 和 `cases` 等指令時，不太容易理解它們的用途。但是透過 AI 的解釋及 Minilib 的範例，可以發現這些指令其實就是將數學證明拆解成不同的推理步驟。

我也了解到，為什麼有些數學證明只需要幾行程式碼就可以完成。因為 Lean 可以利用已經建立的定理、假設及公理，直接取得所需要的證明。

當所有的證明目標都完成，並且通過 Lean 核心的型別檢查，在沒有跳過證明的情況下，就代表這個定理在所使用的公理與邏輯規則下成立。

我認為使用 AI 搭配 Lean 學習數學，可以幫助我更清楚了解數學證明的原理，也能培養程式設計及邏輯思考的能力。

## 十、參考資料

1. [Lean Minilib](https://github.com/ccc-lean/lean-minilib/)
2. [Minilib Logic 原始碼](https://github.com/ccc-lean/lean-minilib/blob/main/Minilib/Logic.lean)
3. [Minilib 數學書](https://ccc-lean.github.io/lean-minilib-books/book/html/Logic.html)
4. [用 Lean 學 AI 數學證明](https://cccbook.github.io/cccbook2026/電腦/數學/用Lean學AI數學證明/)
5. [用 Lean 學數學](https://cccbook.github.io/cccbook2026/電腦/數學/用Lean學數學/)
6. [Lean 官方安裝教學](https://lean-lang.org/install/)
7. [Lean 手動安裝教學](https://lean-lang.org/install/manual/)