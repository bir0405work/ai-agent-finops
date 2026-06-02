# 🪐 AI Agent FinOps

一個專注於 **Google Cloud Platform (GCP) FinOps 成本優化與 SRE 監控**的 AI 智慧 Agent 專案。本專案旨在透過 AI 技術協助雲端維運人員（SRE/DevOps）與財務管理人員自動化分析帳單數據、審查雲端成本，並快速診斷 SRE 監控警報以提供具體可行的維運建議。

---

## 🎯 專案核心定位

本 Agent 採用 ReAct（Reasoning and Acting）架構，專門處理與 GCP 雲端成本及監控相關的查詢。

### 核心功能與應用場景
1. **💸 GCP 帳單與成本異常分析 (FinOps)**
   - *使用者情境：* 「為什麼昨天的雲端花費突然暴增？」
   - *Agent 行為：* 自動調用 Cloud Billing API 唯讀權限查詢最新帳單與歷史費用，交叉比對服務使用量，定位出造成費用異常的具體 GCP 服務（例如：Cloud Run 或 BigQuery）。
2. **🚨 SRE 監控警報與日誌診斷 (SRE Monitoring)**
   - *使用者情境：* 「系統收到前端服務高延遲的 Alert，請幫忙排查。」
   - *Agent 行為：* 調用 Cloud Monitoring API 查詢作用中的警報與系統指標，分析相關錯誤日誌（Cloud Logging），快速完成根因分析並提出修復與緩解步驟。

---

## 📂 專案目錄結構

```text
ai-agent-finops/
├── finops-agent/          # 基於 google-agents-cli 與 ADK 開發的 Agent 主程式
│   ├── app/               # Agent 核心邏輯與 FastAPI 後端服務
│   ├── tests/             # 單元測試與整合測試
│   ├── pyproject.toml     # Python 專案與依賴配置 (uv)
│   └── README.md          # Agent 開發與部署詳細指南
├── docs/                  # 專案相關輔助文件與設計文件
├── DESIGN_SPEC.md         # 專案設計規格說明書（包含工具與安全規則限制）
├── _bmad/                 # Agent 基準測試與評估配置 (BMAD)
└── _bmad-output/          # 評估報告輸出目錄
```

---

## 🛡️ 安全限制與安全規則

為確保雲端基礎設施的安全，本 Agent 設計遵循以下嚴格的安全限制：
* **唯讀操作 (Read-Only Actions)**：Agent 僅能查詢資料，絕對無法執行任何修改或破壞性的雲端操作（例如：無法建立、刪除或修改任何基礎設施資源）。
* **領域聚焦 (Domain Focus)**：Agent 會主動拒絕回答與 GCP FinOps 或 SRE 監控無關的問題。

---

## 🚀 快速開始

若要進行開發、調試或在本地執行 Agent Playground，請切換至 `finops-agent` 目錄下進行：

```bash
# 1. 切換至 Agent 主程式目錄
cd finops-agent

# 2. 安裝相依套件與 ADK 工具
agents-cli install

# 3. 啟動本地開發測試遊樂場 (Playground)
agents-cli playground
```

*詳細的開發與部署指南請參考 [finops-agent/README.md](file:///Users/awawa/worksapace/antigravity/ai-agent-finops/finops-agent/README.md)。*
