#SAAS - Software as a service
#SAAS products works based on subscription
#micro SAAS products - copy ai
#API card for groq - this is private

import streamlit as st
from groq import Groq


#set-up page configuration - top small bar
st.set_page_config(
    page_title="Viral Post Generator",
    page_icon="🚀",
    layout="centered"
)
#API set up
try:
    client = Groq(api_key=st.secrets["GROQ_API_KEY"])
except Exception as e:
    st.error("API key error! Please check your API Key")
#UI design
st.title("🚀AI Viral Post Generator")
st.markdown("-------------------------------------------------")
st.write("Enter your topic and get a viral post")
topic = st.text_area("What is your post about?", placeholder="Ex: Chennai in 2050...")
language = st.selectbox("Select Language", ["Tamil", "English", "Tanglish"])
col1, col2, col3 = st.columns([1,2,3])
with col2:
    generate_button = st.button("Generate Post", type="primary", use_container_width=True)
if generate_button:
    if not topic.strip(): #strip() removes the unwanted space in the front and end
        st.warning("Please enter a topic")
    else:
        with st.spinner("AI is thinking..."):
            #PROMPT ENGINEERING
            prompt = f"""
            Act as a professional social media influencer 
            write an engaging, viral LinkedIn/Instagram post about : {topic}
            STRICT REQUIREMENT : Write the post in **{language}**
            Rules:
            1. Start with a catchy Hook/Headline
            2. Use Bullet points
            3. Include relevant emojis
            4. End with asking questions to audience
            5. Add 5 trending hashtags
            """
            #sending request to groq
            try:
                chat_completion = client.chat.completions.create(
                    messages = [{"role": "user", "content": prompt}],
                    model = "llama-3.3-70b-versatile"
                )
                ai_response = chat_completion.choices[0].message.content
                st.balloons()
                st.success("Your Viral post is Ready!")
                st.markdown(ai_response)
                st.info("Tip: Copy This and Post it on your Linkedin/Instagram")
            except Exception as e:
                st.error(f"Error: {e}")