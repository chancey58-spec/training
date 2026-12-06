# tools：公開頁產生程式

`training_pages.py` 產生評鑑網的公開頁內容：

- 在六個案例頁（local、reading、international、farming、maker、aesthetics）插入「課程設計與實施的證據」表；已經插入過的頁面會自動跳過。
- 以 `guide.html` 為版型，整頁重建 `five-steps.html`、`rubric-calibration.html`、`sel-check.html`、`ai-review.html`（手改過這四頁的內容會被覆蓋，請改程式裡的文字再重新產生）。
- 在 `guide.html` 方法論區加入四頁的連結（已經有就跳過）。

執行：在 training 根目錄執行 `python tools/training_pages.py`。只用到 Python 內建模組。改完記得把新頁面加進個人總站的 `sitemap.xml`。

密碼頁與老師專區（eval、jh、sel、es 等）不在這支程式的範圍內，請勿用它處理。
