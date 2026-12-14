# Rime Onion Mixin Configuration (洋蔥注音 Mixin 方案)

本倉庫為 Rime 輸入法（鼠鬚管 Squirrel）的用戶設定備份，主要基於 **洋蔥 (Onion)** 方案系列進行高度自定義。

## ⚠️ 注意事項
- **環境限定**：本設定僅保證在我的 **MacBook Desktop** 環境下正常運作。
- **版本資訊**：
  - **Squirrel**: v1.1.2
  - **Onion Settings**: 2026-01-25 更新

## 🛠️ 常見配置
- **切換單行/雙行顯示**：
  - 編輯 `bo_mixin[1-4].custom.yaml`。
  - 修改 `translator/preedit_format` 項目的 `__include` 路徑：
    - **單行 (Back 樣式)**：`element_bopomo:/preedit_b_...`
    - **雙行 (Paragraph 樣式)**：`element_bopomo:/preedit_p_...`
- **Shift 鍵中英切換**：
  - 編輯 `default.custom.yaml`。
  - 在 `ascii_composer/switch_key` 下設定 `Shift_L` 或 `Shift_R`：
    - `inline_ascii`: 切換為英文，輸入內容留在預編輯區。
    - `commit_text`: 提交當前候選字並切換為英文。
    - `noop`: 停用該按鍵的單獨切換功能。
- **特定 App 自動切換英文 (ascii_mode)**：
  - 編輯 `squirrel.custom.yaml`。
  - 在 `patch` 下方加入 `app_options/BundleID: { ascii_mode: true }`。
  - **如何取得 Bundle ID**：
    - 在終端機執行：`osascript -e 'id of app "應用程式名稱"'` (例如 `"Warp"`)。
    - 或查看應用程式內的 `Contents/Info.plist`。
  - 修改後務必點擊 **「佈署」 (Deploy)** 生效。

## 🧩 個人擴充（不怕洋蔥更新覆蓋）
自己的東西都放在洋蔥不會提供的檔案裡，更新洋蔥時直接覆蓋洋蔥的檔即可。

| 檔案 | 用途 | 誰維護 |
|---|---|---|
| `personal_words.dict.yaml` | 自己的詞與權重，參與整句組字（格式與權重說明寫在檔頭） | 自己 |
| `personal_phrase.txt` | 自訂短語（原本洋蔥的 `bo_mixin_phrase.txt` 會隨更新被覆蓋，改用這份） | 自己 |
| `personal.extended.dict.yaml` | 外殼：照抄原本詞庫的匯入清單，最前面加上 `personal_words` | `tools/personal_dict.py` 產生，不要手改 |
| `bo_mixin[1-4].custom.yaml` | 把 `translator/dictionary` 指到 `personal.extended`、`lua_custom_phrase/user_dict` 指到 `personal_phrase` | 自己 |

- **加詞**：編輯 `personal_words.dict.yaml` → 佈署。只加自己常打又常選錯的詞；權重給太高，同音的其他詞會被壓到後面。
- **更新洋蔥後**：覆蓋洋蔥的檔 → 執行 `python3 tools/personal_dict.py`（洋蔥的匯入清單有變才會改寫外殼）→ 佈署。可以先用 `--check` 看外殼是不是最新的。
- **適用範圍**：`personal_words` 用帶聲調的地球拼音編碼，洋蔥的注音、雙拼方案與 Rime 官方的注音、地球拼音都用這種編碼，可以共用；朙月拼音（不帶聲調）與形碼方案不行。換方案時用 `--base` 指定那個方案原本的詞庫、`--out` 給外殼另一個名稱，再在那個方案的 custom.yaml 把 `translator/dictionary` 指過去。短語檔的編碼是實際按鍵，只能給同一種鍵盤排列的方案用；不是洋蔥 lua 短語的方案，對應的設定是 `custom_phrase/user_dict`。

## 🔗 相關連結
- [洋蔥方案原始倉庫 (Onion_Rime_Files)](https://github.com/oniondelta/Onion_Rime_Files)
- [Rime 官方文件](https://github.com/rime/home/wiki)

---
*本倉庫僅供私人備份與學習交流使用。*
