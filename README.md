# Mandarin AI Studio｜華語教學智慧備課中心

## 專案內容
- `index.html`：GitHub Pages 整合首頁
- `tools/`：8 個獨立 HTML 教學工具
- `assets/style.css`：共用介面樣式
- `streamlit/app.py`：可獨立部署的 Streamlit 教學輔助應用（示範版）

## 本版功能定位
本專案不需要 API Key 即可操作。各工具會依照輸入內容在瀏覽器端產生結構化提示詞或教材草稿，再交由教師選用的生成式 AI 執行。這樣可避免把 API 金鑰暴露在公開 GitHub 前端。若要加入真正的 AI API 呼叫，必須放在伺服器端或 Streamlit Secrets，不能寫在 HTML/JavaScript 中。

## GitHub Pages 部署
1. 建立一個 GitHub repository。
2. 將本專案所有檔案上傳至 repository 根目錄。
3. 進入 Settings → Pages。
4. 在 Build and deployment 選擇 Deploy from a branch。
5. Branch 選 `main`、資料夾選 `/ (root)`，儲存。
6. 等待部署完成，使用 GitHub Pages 提供的網址。
7. 首頁及工具頁不得放入姓名、學號或其他個人識別資訊。

## Streamlit Cloud 部署（選用）
1. 將 `streamlit/app.py` 放到 GitHub repository。
2. 確認同一層有 `requirements.txt`。
3. 到 Streamlit Community Cloud 建立 App，選擇 repository、branch 與 `streamlit/app.py`。
4. 本示範不需 API Key。

## 重要提醒
- 「教材程度比對」提供初步教學判讀及官方查詢入口，不是官方詞彙等級資料庫；請勿將 AI 初判當作正式級別。
- AI 生成教材須由教師檢核正確性、文化適切性及學習者程度。
- 若老師要求 8 個以上「獨立應用程式」，本專案提供 8 個不同 HTML 工具頁面；請向老師確認其對「獨立應用程式」的認定是否要求獨立部署網址或獨立 repository。
