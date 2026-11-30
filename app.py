import streamlit as st
import urllib.request
import urllib.parse

st.set_page_config(page_title="Student AI Tutor", page_icon="🎓")

st.title("🎓 மாணவர்களுக்கான இலவச AI வழிகாட்டி")
st.write("தமிழ், ஆங்கிலம், இந்தி உட்பட எந்த மொழியிலும் உங்கள் பாட சந்தேகங்களைக் கேளுங்கள்!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("உங்கள் கேள்வியை இங்கே கேளுங்கள்...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("பதில் தயாராகிறது..."):
            try:
                s = chr(47)
                query = "Answer clearly for a school student in the exact same language: " + prompt
                url = "https:" + s + s + "text.pollinations.ai" + s + urllib.parse.quote_plus(query)
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=30) as res:
                    reply = res.read().decode("utf-8")
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception:
                st.error("இணையம் மெதுவாக உள்ளது. மீண்டும் முயற்சிக்கவும்.")
