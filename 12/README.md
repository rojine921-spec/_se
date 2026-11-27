# 第12週：從 LLM API 到 Agent

## 學習目標
使用 Python 模擬 LLM API，理解訊息格式、對話歷史、工具選擇、工具結果回傳以及 Agent Loop。此專案為規則式模擬，不會連線至真正的 LLM，也不需要 API Key。

## 系統架構
使用者 → Mock LLM → 選擇工具（若需要）→ Python 執行工具 → 結果回傳模型 → 最終回答。

## 程式說明
- `mock_llm.py`：共用的模擬模型與計算機、時間工具。
- `01_llm_api.py`：示範 messages 與 response。
- `02_chatbot.py`：保留對話歷史。
- `03_tool_calling.py`：示範模型選擇工具及程式執行工具。
- `04_agent.py`：整合對話歷史與有限步數的工具執行迴圈。
- `test_agent.py`：六項自動化測試。

## 執行方式
需要 Python 3，無第三方套件。

```sh
python 01_llm_api.py
python 02_chatbot.py
python 03_tool_calling.py
python 04_agent.py
python -m unittest -v
```
互動程式輸入 `exit` 離開。

## 測試情境
| 輸入 | 預期結果 |
|---|---|
| 25 * 16 | 400.0 |
| 我叫 rojine，下一輪詢問我的名字 | rojine |
| 現在時間 | 電腦本機時間 |
| 1 / 0 | 錯誤訊息 |
| 什麼是 LLM？ | 概念說明 |
| 最大步數設為 1，要求計算 | 步數上限訊息 |

## 實際執行成果

### 1. LLM API 與 Chatbot
使用 Python 3.14.6 執行程式，成功取得模擬模型的回答，並驗證對話記憶功能：輸入「我叫 rojine」後，模型能在下一輪回答名字。

![LLM API 與 Chatbot 執行截圖](images/chatbot.png)

### 2. AI Agent
成功回答 LLM 概念、透過計算工具取得 25 * 16 = 400.0、保留姓名資訊，以及處理除以零的錯誤。

![AI Agent 執行截圖](images/agent.png)

### 3. 自動化測試
執行 `python -m unittest -v`，截圖顯示以下六項測試均為 `ok`。

| 測試 | 結果 |
|---|---|
| test_calculator | PASS |
| test_clock | PASS |
| test_division_by_zero | PASS |
| test_memory | PASS |
| test_normal_answer | PASS |
| test_step_limit | PASS |

![六項自動化測試截圖](images/test.png)

六項測試均通過（6/6）。獨立執行 `03_tool_calling.py` 尚未附上截圖，但 Agent 的計算工具已驗證。

## 學習紀錄與心得
本次透過 AI 解說與 Python 實作，從模擬 API 開始，逐步加入對話歷史、工具呼叫及 Agent Loop。從執行結果可以看出，模型負責選擇工具，Python 負責執行，再把結果交回模型產生回答。對話記憶則是透過保存 messages 達成。除以零的測試也展示了錯誤處理的重要性。這次使用規則式模擬，有助於理解 Agent 的基本架構，未來可進一步串接真正的 LLM API。

## 限制
此模型僅支援預設規則、單一二元算式及本機時間查詢。對話記憶僅存在執行期間。迴圈可處理工具回傳，但目前模擬模型每次最多提出一次工具呼叫；不代表真正 LLM 的推理能力。

## AI 使用聲明
本專案使用 ChatGPT 協助解釋概念、產生範例程式與測試設計。已附上本人提供的三張實際執行截圖；學習心得由 ChatGPT 協助整理。
