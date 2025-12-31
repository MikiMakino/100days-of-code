# おせちを重箱に詰めるアプリ

Streamlitで作成した、おせち料理を重箱に詰めるインタラクティブなWebアプリケーションです。

## 機能

- 9種類のおせち料理から選択
- 3×3のグリッドに自由に配置
- 各おせちの縁起や意味を表示
- 完成時にバルーン演出
- リセット・取り出し機能

## おせち料理の種類

1. 黒豆 - まめに働く・健康
2. 数の子 - 子孫繁栄
3. 伊達巻 - 学問成就・知恵
4. 栗きんとん - 金運・豊かさ
5. 海老 - 長寿（腰が曲がるまで）
6. 結び昆布 - よろこぶ・良縁
7. 紅白かまぼこ - 祝い・日の出
8. 田作り - 五穀豊穣
9. れんこん - 先を見通す

## 使い方

### インストール

```bash
pip install streamlit
```

### 実行

```bash
streamlit run osechi.py
```

### 操作方法

1. おせち料理をセレクトボックスから選択
2. 重箱の「＋」ボタンをクリックしてマスを選択
3. 「選択マスに入れる」ボタンをクリックして配置
4. 全てのマスを埋めると完成！

## 必要なファイル

- `osechi.py` - メインのアプリケーションファイル
- `osechi_images/` - おせち料理の画像フォルダ
  - osechi_kuromame.png
  - osechi_kazunoko.png
  - osechi_datemaki.png
  - osechi_kurikinton.png
  - osechi_ebi.png
  - osechi_kombu.png
  - osechi_kamaboko.png
  - osechi_tazukuri.png
  - osechi_renkon.png

## 技術スタック

- Python
- Streamlit
- HTML/CSS (カスタムスタイリング)

## ライセンス

MIT
