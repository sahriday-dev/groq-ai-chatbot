import streamlit as st
from groq import Groq

st.set_page_config(page_title="Sahriday's Groq AI", page_icon="⚡")

st.title("⚡ Sahriday's Groq AI Chatbot")
st.caption("Llama3-70b @ 1900 tokens/sec · Faster than ChatGPT")

api_key = st.text_input("Enter your Groq API Key", type="password", placeholder="gsk_")

if api_key:
    client = Groq(api_key=api_key)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask me anything..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking at 1900 tokens/sec..."):
                stream = client.chat.completions.create(
                    messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                    model="llama3-70b-8192",
                    temperature=0.7,
                    max_tokens=2048,
                    stream=True,
                )
                response = st.write_stream(chunk.choices[0].delta.content or "" for chunk in stream)
        st.session_state.messages.append({"role": "assistant", "content": response})
else:
    st.info("🔑 Get free Groq API key instantly → [console.groq.com/keys](https://console.groq.com/keys)")

st.sidebar.success("Built by Sahriday · 1st year CSE-AI · Available for remote internships 25+ hrs/week")
