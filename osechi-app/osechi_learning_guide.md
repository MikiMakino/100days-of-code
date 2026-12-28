# おせちアプリ コード学習ガイド

このドキュメントは、`osechi.py`のコードを理解するための学習ガイドです。

## 目次
1. [基本構造](#基本構造)
2. [Streamlitの基礎](#streamlitの基礎)
3. [状態管理（Session State）](#状態管理session-state)
4. [カスタムCSS](#カスタムcss)
5. [グリッドレイアウト](#グリッドレイアウト)
6. [インタラクション](#インタラクション)

---

## 基本構造

### 1. インポート
```python
import streamlit as st
from pathlib import Path
```
- `streamlit`: Webアプリを作成するためのライブラリ
- `pathlib.Path`: ファイルパスを扱うためのモジュール

### 2. ページ設定
```python
st.set_page_config(page_title="🎍 おせちを重箱に詰めるアプリ", layout="centered")
```
- **重要**: `set_page_config`は**最初に**呼ぶ必要がある
- `page_title`: ブラウザのタブに表示されるタイトル
- `layout="centered"`: コンテンツを中央に配置

---

## Streamlitの基礎

### タイトルとテキスト表示
```python
st.title("おせちを重箱に詰めるアプリ")
st.write("説明文...")
st.subheader("1. おせちを選ぶ")
st.caption("選択中のマスは朱色の枠になります")
```

| 関数 | 用途 | サイズ |
|------|------|--------|
| `st.title()` | メインタイトル | 最大 |
| `st.subheader()` | セクション見出し | 中 |
| `st.write()` | 通常テキスト | 通常 |
| `st.caption()` | 補足説明 | 小 |
| `st.info()` | 情報メッセージ（青い背景） | - |
| `st.success()` | 成功メッセージ（緑の背景） | - |

### セレクトボックス
```python
item = st.selectbox(
    "おせちを選ぶ",
    list(osechi_items.keys()),
    label_visibility="collapsed"
)
```
- 第1引数: ラベル
- 第2引数: 選択肢のリスト
- `label_visibility="collapsed"`: ラベルを非表示にする

---

## 状態管理（Session State）

Streamlitは**リロードのたびにコードを最初から実行**します。
データを保持するには`st.session_state`を使います。

### 初期化パターン
```python
if "jubako" not in st.session_state:
    st.session_state.jubako = [None] * GRID_SIZE
```

このアプリで管理している状態:

| 変数名 | 型 | 用途 |
|--------|-----|------|
| `jubako` | list | 9マスの重箱の状態（何が入っているか） |
| `selected_idx` | int | 現在選択中のマスの番号（0-8） |
| `last_added` | str or None | 最後に詰めたおせちの名前 |
| `completed` | bool | 完成したかどうか |

### 状態の読み書き
```python
# 読み取り
current_selection = st.session_state.selected_idx

# 書き込み
st.session_state.selected_idx = 5
```

### リロード（再実行）
```python
st.rerun()
```
- ボタンを押した後、画面を更新するために使用
- 状態を変更した後に呼ぶと、UIが更新される

---

## カスタムCSS

Streamlitのデフォルトスタイルを上書きするために、CSSを使います。

### CSS適用方法
```python
st.markdown("""
<style>
/* CSSコード */
</style>
""", unsafe_allow_html=True)
```

### このアプリで使っているテクニック

#### 1. ボタンのスタイル変更
```css
div[data-testid="column"] button[kind="secondary"]{
    width: 100%;
    height: 150px;
    border: 3px solid #d4af37 !important;
    background: linear-gradient(135deg, #fdf5e6 0%, #f5e6d3 100%) !important;
}
```
- `div[data-testid="column"]`: グリッド内のボタンだけに適用
- `button[kind="secondary"]`: セカンダリボタン（空マス用）
- `!important`: Streamlitのデフォルトスタイルを強制上書き
- `linear-gradient`: グラデーション背景

#### 2. ホバーエフェクト
```css
div[data-testid="column"] button[kind="secondary"]:hover{
    transform: scale(1.05) !important;
    box-shadow: 0 4px 8px rgba(0,0,0,0.15) !important;
}
```
- `:hover`: マウスを乗せたときのスタイル
- `transform: scale(1.05)`: 1.05倍に拡大
- `box-shadow`: 影を追加

#### 3. トランジション（アニメーション）
```css
transition: all 0.3s ease !important;
```
- `all`: 全てのプロパティの変化をアニメーション化
- `0.3s`: 0.3秒かけて変化
- `ease`: 滑らかな加速・減速

---

## グリッドレイアウト

3×3のマス目を作るには、Streamlitの`columns`を使います。

### グリッドの作り方
```python
for row in range(3):  # 3行
    cols = st.columns(3)  # 3列
    for col in range(3):
        idx = row * 3 + col  # 0-8の番号を計算
        with cols[col]:
            # この中にボタンや画像を配置
```

**計算例:**
- row=0, col=0 → idx=0 (左上)
- row=0, col=2 → idx=2 (右上)
- row=2, col=2 → idx=8 (右下)

### 選択枠の実装
```python
border = "4px solid #8B0000" if selected else "2px solid transparent"
st.markdown(
    f'<div style="border:{border}; border-radius:14px; padding:4px;">',
    unsafe_allow_html=True
)
```
- 選択中のマスだけ朱色の太い枠を表示
- `f'文字列'`: f-stringで変数を埋め込む

---

## インタラクション

### ボタンの基本
```python
if st.button("ボタンテキスト", key="unique_key"):
    # ボタンが押されたときの処理
    st.session_state.some_value = "new value"
    st.rerun()
```

- `key`: ボタンを一意に識別するためのID（必須）
- ループ内では`key=f"cell_{idx}"`のように動的に生成

### このアプリのボタン処理

#### 1. 空マス選択ボタン
```python
if st.button("＋", key=f"cell_{idx}", type="secondary"):
    st.session_state.selected_idx = idx
    st.rerun()
```
- `type="secondary"`: セカンダリスタイル（グレー）

#### 2. おせちを詰めるボタン
```python
if st.button("🥢 選択マスに入れる"):
    idx = st.session_state.selected_idx
    st.session_state.jubako[idx] = item  # 選択中のおせちを配置
    st.session_state.last_added = item   # 最後に追加した料理を記録

    # 全部埋まったかチェック
    if all(x is not None for x in st.session_state.jubako) and not st.session_state.completed:
        st.session_state.completed = True

    st.rerun()
```

**重要な処理:**
1. 現在選択中のマスに、選択中のおせちを配置
2. 全てのマスが埋まっているかチェック（`all()`関数）
3. 初めて完成したときだけ`completed`をTrueにする

#### 3. 完成演出
```python
if st.session_state.completed:
    st.balloons()  # バルーンアニメーション
    st.success("🎉 完成！おせち重箱ができました。よいお年を！")
```

---

## データ構造

### 辞書（dict）の活用
```python
osechi_items = {
    "黒豆": "osechi_images/osechi_kuromame.png",
    "数の子": "osechi_images/osechi_kazunoko.png",
    # ...
}

osechi_meanings = {
    "黒豆": "まめに働く・健康",
    "数の子": "子孫繁栄",
    # ...
}
```

**使い方:**
```python
# 名前から画像パスを取得
image_path = osechi_items["黒豆"]  # "osechi_images/osechi_kuromame.png"

# 名前から意味を取得（存在しない場合はデフォルト値）
meaning = osechi_meanings.get("黒豆", "（意味は未設定）")
```

### 画像の表示
```python
path = Path(osechi_items[cell])
if path.exists():
    st.image(str(path), use_container_width=True)
else:
    st.warning("画像が見つかりません")
```
- `Path.exists()`: ファイルが存在するかチェック
- `use_container_width=True`: コンテナの幅に合わせる

---

## 学習のポイント

### 初級者が学べること
1. ✅ Streamlitの基本的な使い方
2. ✅ ボタンとセレクトボックスの使い方
3. ✅ 状態管理（Session State）
4. ✅ 画像の表示

### 中級者が学べること
1. ✅ グリッドレイアウトの構築
2. ✅ カスタムCSSでデザインをカスタマイズ
3. ✅ 条件分岐を使った動的UI
4. ✅ リストと辞書の活用

### 上級者が学べること
1. ✅ CSSトランジション/アニメーション
2. ✅ 複雑な状態管理
3. ✅ パフォーマンスを考慮した再描画
4. ✅ ユーザー体験の設計

---

## 練習課題

### 初級
1. タイトルの絵文字を変えてみよう
2. ボタンのテキストを変更してみよう
3. 新しいおせち料理を1つ追加してみよう

### 中級
1. グリッドを4×4に変更してみよう
2. ボタンの色を変えてみよう
3. 完成時のメッセージを変えてみよう

### 上級
1. 重箱を2段（2つのグリッド）にしてみよう
2. おせちの個数制限機能を追加してみよう
3. 配置のパターンを保存・読み込みできるようにしてみよう

---

## トラブルシューティング

### よくあるエラー

#### エラー1: `DuplicateWidgetID`
```
DuplicateWidgetID: There are multiple identical st.button widgets with key='xxx'.
```
**原因**: 同じ`key`を複数のボタンで使っている
**解決**: keyをユニークにする（例: `key=f"cell_{idx}"`）

#### エラー2: 画像が表示されない
**原因**: 画像ファイルのパスが間違っている
**解決**:
- ファイルパスを確認
- `Path.exists()`でファイルの存在を確認

#### エラー3: 状態がリセットされる
**原因**: `st.session_state`を使っていない
**解決**: 保持したいデータは必ず`st.session_state`に保存

---

## 参考リンク

- [Streamlit公式ドキュメント](https://docs.streamlit.io/)
- [Streamlit APIリファレンス](https://docs.streamlit.io/library/api-reference)
- [CSS基礎](https://developer.mozilla.org/ja/docs/Web/CSS)

---

**学習を楽しんでください！** 🎍
