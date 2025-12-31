import streamlit as st
from pathlib import Path

st.set_page_config(page_title="🎍 おせちを重箱に詰めるアプリ", layout="centered")

st.title("おせちを重箱に詰めるアプリ")
st.write("好きなおせち料理を選んで、重箱のマスに詰めていきましょう。全て詰めると完成です！")

# 画像パス
osechi_items = {
    "黒豆": "osechi_images/osechi_kuromame.png",
    "数の子": "osechi_images/osechi_kazunoko.png",
    "伊達巻": "osechi_images/osechi_datemaki.png",
    "栗きんとん": "osechi_images/osechi_kurikinton.png",
    "海老": "osechi_images/osechi_ebi.png",
    "結び昆布": "osechi_images/osechi_kombu.png",
    "紅白かまぼこ": "osechi_images/osechi_kamaboko.png",
    "田作り": "osechi_images/osechi_tazukuri.png",
    "れんこん": "osechi_images/osechi_renkon.png",
}

# 意味（縁起）
osechi_meanings = {
    "黒豆": "まめに働く・健康",
    "数の子": "子孫繁栄",
    "伊達巻": "学問成就・知恵",
    "栗きんとん": "金運・豊かさ",
    "海老": "長寿（腰が曲がるまで）",
    "結び昆布": "よろこぶ・良縁",
    "紅白かまぼこ": "祝い・日の出",
    "田作り": "五穀豊穣",
    "れんこん": "先を見通す",
}



GRID_SIZE = 9

# state init
if "jubako" not in st.session_state:
    st.session_state.jubako = [None] * GRID_SIZE
if "selected_idx" not in st.session_state:
    st.session_state.selected_idx = 0
if "last_added" not in st.session_state:
    st.session_state.last_added = None
if "completed" not in st.session_state:
    st.session_state.completed = False

# CSS（改善版）
st.markdown("""
<style>
/* 空マスボタン */
div[data-testid="column"] button[kind="secondary"]{
    width: 100%;
    height: 150px;
    border: 3px solid #d4af37 !important;
    border-radius: 8px !important;
    background: linear-gradient(135deg, #fdf5e6 0%, #f5e6d3 100%) !important;
    font-size: 48px !important;
    color: #d4af37 !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1) !important;
}

div[data-testid="column"] button[kind="secondary"]:hover{
    background: linear-gradient(135deg, #fff8e7 0%, #ffefd5 100%) !important;
    border-color: #b8860b !important;
    transform: scale(1.05) !important;
    box-shadow: 0 4px 8px rgba(0,0,0,0.15) !important;
}

/* 選択ボタン */
div[data-testid="column"] button[kind="primary"]{
    width: 100%;
    margin-top: 8px;
    background: #8b4513 !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 8px !important;
    font-size: 14px !important;
    transition: all 0.3s ease !important;
}

div[data-testid="column"] button[kind="primary"]:hover{
    background: #a0522d !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 8px rgba(139,69,19,0.3) !important;
}

/* 画像コンテナ */
div[data-testid="stImage"]{
    transition: transform 0.3s ease;
    border-radius: 8px;
    overflow: hidden;
}

div[data-testid="stImage"]:hover{
    transform: scale(1.05);
}

/* キャプション */
div[data-testid="column"] p[data-testid="stCaptionContainer"]{
    text-align: center;
    font-weight: 600;
    color: #8b4513;
    margin-top: 4px;
}
</style>
""", unsafe_allow_html=True)

st.subheader("1. おせちを選ぶ")
item = st.selectbox(
    "おせちを選ぶ",
    list(osechi_items.keys()),
    label_visibility="collapsed"
)

# 直前に詰めたおせちの意味を表示
if st.session_state.last_added:
    name = st.session_state.last_added
    st.info(f"🥢 **{name}** を詰めました ー 意味：**{osechi_meanings.get(name, '（意味は未設定）')}**")

st.subheader("2. 詰めたい場所の「＋」をクリックして選ぶ")
st.caption("選択中のマスは朱色の枠になります")

# 3x3 grid
for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        idx = row * 3 + col
        with cols[col]:
            selected = (idx == st.session_state.selected_idx)
            cell = st.session_state.jubako[idx]

            # 選択枠の強調は「上に表示する枠」で表現（ボタン自体はCSSで共通化）
            border = "4px solid #8B0000" if selected else "2px solid transparent"
            st.markdown(
                f'<div style="border:{border}; border-radius:14px; padding:4px;">',
                unsafe_allow_html=True
            )

            if cell is None:
                # 空マス：＋ボタンで選択
                if st.button("＋", key=f"cell_{idx}", type="secondary"):
                    st.session_state.selected_idx = idx
                    st.rerun()
            else:
                # 画像が入ってるマス：画像表示＋「このマスを選択」ボタン
                path = Path(osechi_items[cell])
                if path.exists():
                    st.image(str(path), use_container_width=True)
                else:
                    st.warning("画像が見つかりません")

                st.caption(cell)

                if st.button("このマスを選択", key=f"select_{idx}"):
                    st.session_state.selected_idx = idx
                    st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)

st.subheader("3. 選択したマスに入れる / 取り出す")

c1, c2, c3 = st.columns(3)

with c1:
    if st.button("🥢 選択マスに入れる"):
        idx = st.session_state.selected_idx
        st.session_state.jubako[idx] = item
        st.session_state.last_added = item

        # 全部埋まったら完成（1回だけバルーン）
        if all(x is not None for x in st.session_state.jubako) and not st.session_state.completed:
            st.session_state.completed = True

        st.rerun()

with c2:
    if st.button("🗑️ 選択マスを空にする"):
        idx = st.session_state.selected_idx
        st.session_state.jubako[idx] = None
        # 取り出したら未完成扱いに戻す（バルーン再発を防ぎつつ、完成解除）
        st.session_state.completed = False
        st.rerun()

with c3:
    if st.button("🔄 全部リセット"):
        st.session_state.jubako = [None] * GRID_SIZE
        st.session_state.selected_idx = 0
        st.session_state.last_added = None
        st.session_state.completed = False
        st.rerun()

# --- 完成演出（画面下に出る）---
if st.session_state.completed:
    st.balloons()
    st.success("🎉 完成！おせち重箱ができました。よいお年を！")
