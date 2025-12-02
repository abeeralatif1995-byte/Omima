import streamlit as st
import requests

st.set_page_config(page_title="Gradio API Chatbot", page_icon="🤖")

st.title("Chat with Your Gradio API Bot")

# Sidebar inputs for API details
st.sidebar.header("API Configuration")
api_url = st.sidebar.text_input(
    "Gradio API URL", 
    value="https://your-app.gradio.app/api/predict/",
    help="Enter the full Gradio API URL (e.g., https://your-app.gradio.app/api/predict/)"
)
api_key = st.sidebar.text_input(
    "API Key", 
    type="password",
    help="Paste your API key/token here (if required)"
)

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

def query_api(message):
    if not api_url:
        return "Please enter the Gradio API URL."
    
    headers = {
        "Authorization": f"Bearer {api_key}" if api_key else "",
        "Content-Type": "application/json"
    }
    
    # Clean empty header keys
    headers = {k: v for k, v in headers.items() if v}
    
    payload = [message]
    
    try:
        response = requests.post(api_url, headers=headers, json=payload)
        response.raise_for_status()
        output = response.json()
        # Assume output is list with first element as reply
        bot_reply = output[0] if isinstance(output, list) else str(output)
    except Exception as e:
        bot_reply = f"Error: {e}"
    
    return bot_reply

# User input
user_input = st.text_input("Your message:", key="input")

if st.button("Send") and user_input.strip():
    reply = query_api(user_input.strip())
    # Update chat history
    st.session_state.chat_history.append(("You", user_input.strip()))
    st.session_state.chat_history.append(("Bot", reply))
    # Clear input box
    st.session_state.input = ""

# Display chat history
for speaker, text in st.session_state.chat_history:
    if speaker == "You":
        st.markdown(f"**{speaker}:** {text}")
    else:
        st.markdown(f"**{speaker}:** {text}")
