import streamlit as st
import random

# --- ページの設定 ---
st.set_page_config(page_title="ふんわりお花占い", page_icon="🌸")

# --- 占いデータ ---
fortune_data = {
    "レッド": ["バラ", "情熱・愛情", "🔴"],
    "イエロー": ["ヒマワリ", "憧れ・光り輝く", "🟡"],
    "ピンク": ["チューリップ", "誠実な愛・思いやり", "💗"],
    "ブルー": ["ネモフィラ", "どこでも成功・可憐", "🔵"],
    "オレンジ": ["ガーベラ", "冒険心・我慢強い", "🟠"]
}

# --- 画面のデザイン ---
st.title("🌸 ふんわりお花占い 🌸")
st.write("今日のあなたの運勢を、お花が教えてくれます。")

name = st.text_input("あなたのお名前を教えてください", placeholder="例：さくら")

if st.button("運勢を占う"):
    if name:
        # 占い実行
        color = random.choice(list(fortune_data.keys()))
        flower, language, icon = fortune_data[color]

        # 演出：風船を飛ばす！
        st.balloons()

        # 結果表示
        st.success(f"### {name}さんの鑑定結果")
        
        # 大きなカードのような表示
        st.markdown(f"""
        ### {icon} ラッキーカラー: **{color}**
        ### 🌷 ラッキーフラワー: **{flower}**
        ### 💬 花言葉: **{language}**
        """)
        
        st.write(f"---")
        st.info(f"✨ {name}さんに素敵な一日が訪れますように！ ✨")
    else:
        st.warning("お名前を入力してくださいね！")

        