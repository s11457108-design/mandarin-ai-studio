import streamlit as st
st.set_page_config(page_title="Mandarin AI Studio", page_icon="📚", layout="wide")
st.title("📚 Mandarin AI Studio")
st.caption("華語教學智慧備課中心｜Streamlit 示範應用")
st.info("此示範版不需 API Key。系統依據教師輸入產生可複製的教學設計提示詞；請教師檢核內容。")
tool = st.sidebar.selectbox("選擇工具", ["學生錯誤診斷", "情境角色扮演", "差異化教材"])
level = st.sidebar.selectbox("學習者程度", ["初級", "中級", "高級"])
if tool == "學生錯誤診斷":
    sentence = st.text_area("學生原句", "昨天我去學校了看老師。")
    intended = st.text_input("預期語意", "昨天我到學校拜訪老師")
    if st.button("產生診斷提示詞"):
        prompt = f"""請以華語作為第二語言教學專家的角度分析句子。
學生原句：{sentence}
預期語意：{intended}
程度：{level}
請判斷是否有錯誤，區分語法錯誤與語用不自然，提供修正版、錯誤位置、可能類型、簡明解釋、三題補救練習及答案。證據不足時請標示不確定，不要武斷推測。"""
        st.text_area("可複製的 AI 診斷提示詞", prompt, height=260)
elif tool == "情境角色扮演":
    scene = st.text_input("生活情境", "在餐廳點餐")
    goal = st.text_area("溝通目標", "詢問價格、點餐並提出特殊需求")
    if st.button("產生角色扮演教案"):
        prompt = f"""請為{level}華語學習者設計情境角色扮演。情境：{scene}。溝通目標：{goal}。
請提供教學目標、角色私有任務卡、必學詞句、自然示範對話、協商任務、活動流程與評量規準。"""
        st.text_area("教案生成提示詞", prompt, height=240)
else:
    topic = st.text_input("共同主題", "健康飲食")
    focus = st.text_area("教學重點", "描述食物、表達喜好、提出建議")
    if st.button("產生差異化教材規劃"):
        prompt = f"""請以主題「{topic}」、教學重點「{focus}」設計初級、中級、高級三種華語教材。
每級提供目標、詞彙句型、教材任務、教師支架、學生產出與評量。清楚呈現詞彙、句法、認知負荷及自主性的差異。"""
        st.text_area("差異化教材提示詞", prompt, height=240)
st.divider()
st.caption("教師提醒：生成內容為備課初稿，正式使用前須核對語言正確性、程度適切性與文化語境。")
