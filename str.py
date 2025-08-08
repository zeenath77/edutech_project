# import streamlit as st
# import requests

# # Set your FastAPI backend URL
# API_URL = "http://localhost:8000"
# import google.generativeai as genai
# genai.configure(api_key="AIzaSyAv6cg6I5R2rlWo-GBJFmgVgVzxCjq8fds")
# model=genai.GenerativeModel(model_name="gemini-2.0-flash")

# st.title("📘 EduTech Adaptive Learning App")

# # Sidebar Navigation with Feedback tab added
# page = st.sidebar.selectbox("Choose a page", ["📤 Submit Learning Data", "📈 Get Recommendations", "📝 View Feedback","chatbot"])

# # ------------------ Page 1: Submit Data --------------------
# if page == "📤 Submit Learning Data":
#     st.header("📤 Submit Your Learning Feedback")

#     with st.form("submission_form"):
#         user_id = st.number_input("User ID", min_value=1, step=1)
#         topic = st.text_input("Topic")
#         time_spent = st.number_input("Time Spent (minutes)", min_value=0)
#         quiz_score = st.number_input("Quiz Score", min_value=0, max_value=100)
#         preference = st.selectbox("Learning Preference", ["video", "text", "mixed"])
#         feedback = st.text_area("Feedback")
#         rating = st.slider("Rate the topic", 1, 5)

#         submitted = st.form_submit_button("Submit")

#         if submitted:
#             payload = {
#                 "user_id": user_id,
#                 "topic": topic,
#                 "time_spent": time_spent,
#                 "quiz_score": quiz_score,
#                 "preference": preference,
#                 "feedback": feedback,
#                 "rating": rating
#             }

#             try:
#                 response = requests.post(f"{API_URL}/submit", json=payload)
#                 if response.status_code == 200:
#                     st.success(response.json()["message"])
#                 else:
#                     st.error(f"Error: {response.text}")
#             except Exception as e:
#                 st.error(f"Connection error: {e}")

# # ------------------ Page 2: Recommendations --------------------
# elif page == "📈 Get Recommendations":
#     st.header("📈 Get Learning Recommendations")

#     user_id = st.number_input("Enter your User ID", min_value=1, step=1)

#     if st.button("Get Recommendations"):
#         try:
#             response = requests.get(f"{API_URL}/", params={"user_id": user_id})
#             if response.status_code == 200:
#                 result = response.json()
#                 if "recommendations" in result:
#                     st.subheader("🧠 Recommended Topics")
#                     for i, topic in enumerate(result["recommendations"], start=1):
#                         st.markdown(f"{i}. **{topic}**")
#                 else:
#                     st.info(result["message"])
#             else:
#                 st.error(f"Error: {response.text}")
#         except Exception as e:
#             st.error(f"Connection error: {e}")

# # ------------------ Page 3: View Feedback --------------------
# elif page == "📝 View Feedback":
#     st.header("📝 View Your Feedback")

#     user_id = st.number_input("Enter your User ID to view feedback", min_value=1, step=1, key="feedback_user")

#     if st.button("Fetch Feedback"):
#         try:
#             response = requests.get(f"{API_URL}/feedback", params={"user_id": user_id})
#             if response.status_code == 200:
#                 feedback_data = response.json().get("feedback", [])
#                 if feedback_data:
#                     st.subheader("📋 Feedback Entries")
#                     for i, entry in enumerate(feedback_data, 1):
#                         st.markdown(f"""
#                         **{i}. Topic:** {entry['topic']}  
#                         ⏱️ **Time Spent:** {entry['time_spent']} mins  
#                         📝 **Quiz Score:** {entry['quiz_score']}  
#                         ❤️ **Preference:** {entry['preference']}  
#                         ⭐ **Rating:** {entry['rating']}  
#                         💬 **Feedback:** {entry['feedback']}  
#                         ---  
#                         """)
#                 else:
#                     st.info("No feedback data found for this user.")
#             else:
#                 st.error(f"Error fetching feedback: {response.text}")
#         except Exception as e:
#             st.error(f"Connection error: {e}")

#     # 🔍 Sentiment analysis section (outside the loop)
#     st.markdown("---")
#     st.subheader("🔍 Analyze New Feedback Sentiment")

#     feedback_text = st.text_area("Enter feedback to analyze sentiment")
#     if st.button("Analyze Sentiment"):
#         if feedback_text.strip() != "":
#             try:
#                 response = requests.post(f"{API_URL}/feedback", json={"feedback": feedback_text})
#                 if response.status_code == 200:
         
#                     sentiment = result.get("Feedback")  # this only works if result is a dict

#                     st.success(f"Sentiment: **{sentiment['label']}** (Confidence: {sentiment['score']:.2f})")
#                 else:
#                     st.error(f"Error analyzing sentiment: {response.text}")
#             except Exception as e:
#                 st.error(f"Connection error: {e}")
#         else:
#             st.warning("Please enter some feedback to analyze.")


# # ------------------ Page 4: Context-Aware Chatbot with Gemini --------------------
# elif page == "🤖 Chatbot":
#     st.header("🤖 Ask EduBot (AI Chatbot)")

#     # Initialize chat history
#     if "chat_history" not in st.session_state:
#         st.session_state.chat_history = []

#     # User input
#     user_input = st.text_area("Ask something about your learning:", key="chat_input")

#     if st.button("Ask"):
#         if user_input.strip() != "":
#             # Append user message to history
#             st.session_state.chat_history.append({"role": "user", "parts": [user_input]})

#             # Prepare Gemini-style structured conversation history
#             chat = model.start_chat(history=st.session_state.chat_history)

#             with st.spinner("EduBot is thinking..."):
#                 try:
#                     response = chat.send_message(user_input)

#                     # Append Gemini reply to history
#                     st.session_state.chat_history.append({"role": "model", "parts": [response.text.strip()]})

#                 except Exception as e:
#                     error_msg = f"Error: {e}"
#                     st.session_state.chat_history.append({"role": "model", "parts": [error_msg]})
#         else:
#             st.warning("Please enter a message.")

#     # Display the entire chat
#     st.markdown("---")
#     st.subheader("🧾 Chat History")
#     for message in st.session_state.chat_history:
#         if message["role"] == "user":
#             st.markdown(f"👩‍🎓 **You:** {message['parts'][0]}")
#         else:
#             st.markdown(f"🤖 **EduBot:** {message['parts'][0]}")


import streamlit as st
import pandas as pd
import requests
import google.generativeai as genai
from pydantic import BaseModel

# ----------------------------
# Configure Gemini
# ----------------------------


genai.configure(api_key="AIzaSyDDMRY73oXt1sQj1cFMSOknF9_0FbqOpWM")  # Replace with your Gemini API key
model = genai.GenerativeModel(model_name="gemini-2.0-flash")


# ----------------------------
# Load Dataset
# ----------------------------
df = pd.read_csv("D:/edutech/edtech_adaptive_learning_dataset.csv")

# ----------------------------
# FastAPI Backend URL (Update this)
# ----------------------------
BASE_URL = "http://127.0.0.1:8000"

# ----------------------------
# Sidebar Navigation
# ----------------------------
page = st.sidebar.selectbox("Choose a page", [
    "📤 Submit Learning Data",
    "📈 Get Recommendations",
    "📝 View Feedback",
    "🤖 Chatbot",
    "🧠 AI Questions"
])

# ----------------------------
# Submit Learning Data Page
# ----------------------------
if page == "📤 Submit Learning Data":
    st.title("📤 EduTech Adaptive Learning - Submit Your Data")

    user_id = st.text_input("👤 Enter your User ID:")
    topic = st.text_input("📚 Topic Studied:")
    time_spent = st.number_input("⏰ Time Spent (minutes):", min_value=0)
    quiz_score = st.number_input("📝 Quiz Score:")
    preference = st.selectbox("🎯 Learning Preference:", ["Visual", "Textual", "Hands-on"])
    feedback = st.text_area("💬 Feedback:")
    rating=st.slider("Rating:",0,5)

    if st.button("Submit"):
        data = {
            "user_id": user_id,
            "topic": topic,
            "time_spent": time_spent,
            "quiz_score": quiz_score,
            "preference": preference,
            "feedback": feedback,
            "rating":rating
        }

        response = requests.post(f"{BASE_URL}/submit", json=data)
        if response.status_code == 200:
            st.success("✅ Data submitted successfully!")
        else:
            st.error("❌ Failed to submit data.")

# ----------------------------
# Get Recommendations Page
# ----------------------------
elif page == "📈 Get Recommendations":
    st.title("📈 Get Personalized Recommendations")
    user_id = st.text_input("👤 Enter your User ID:")
    if st.button("Get Recommendations"):
        response = requests.get(f"{BASE_URL}/recommendations/{user_id}")

        if response.status_code == 200:
            recommendations = response.json().get("recommendations", [])
            st.subheader("🎯 Recommendations:")
            for r in recommendations:
                st.markdown(f"- {r}")
        else:
            st.error("❌ Failed to fetch recommendations.")

# ----------------------------
# View Feedback + Sentiment Analysis


# ----------------------------
# View Feedback + Sentiment
# ----------------------------
elif page == "📝 View Feedback":
    st.title("📝 View Your Feedback")
    user_id = st.text_input("👤 Enter your User ID to view feedback")

    if st.button("Get Feedback"):
        if user_id.isdigit():
            response = requests.get(f"{BASE_URL}/get_feedback/{user_id}")
            if response.status_code == 200:
                result = response.json()
                feedback_list = result.get("feedback", [])
                sentiment = result.get("sentiment")

                if feedback_list:
                    st.subheader("🗣️ Feedback:")
                    for fb in feedback_list:
                        st.markdown(f"- {fb}")
                else:
                    st.info("No feedback available.")

                if sentiment:
                    st.subheader("📊 Sentiment Analysis:")
                    st.write(f"Overall Sentiment: **{sentiment}**")
            else:
                st.error("❌ Could not fetch feedback.")
        else:
            st.warning("Please enter a valid numeric User ID.")

# ----------------------------
# Gemini Chatbot Page
# ----------------------------
elif page == "🤖 Chatbot":
    st.title("🤖 EduBot: Ask Anything About Your Learning")

    # Initialize chat session once
    if "chat" not in st.session_state:
        st.session_state.chat = model.start_chat(history=[])

    # Display prior messages
    for msg in st.session_state.chat.history:
        role = "user" if msg.role == "user" else "assistant"
        with st.chat_message(role):
            st.markdown(msg.parts[0].text)

    # Input field for user prompt
    user_input = st.chat_input("Ask your doubts here...")
    if user_input:
        with st.chat_message("user"):
            st.markdown(user_input)

        try:
            response = st.session_state.chat.send_message(user_input)
            with st.chat_message("assistant"):
                st.markdown(response.text)
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

    # Clear chat session
    if st.button("🧹 Clear Chat"):
        del st.session_state["chat"]
        st.rerun()
# ----------------------------
# Standalone AI Question Generator from Topic
# ----------------------------
elif page == "🧠 Generate Questions from Topic":
    st.title("📚 AI Question Generator")
    st.markdown("Generate 3 insightful questions using Gemini API")

    topic = st.text_input("Enter a topic to generate questions:")

    if st.button("Generate Questions"):
        if topic.strip() == "":
            st.warning("Please enter a topic.")
        else:
            with st.spinner("Generating..."):
                try:
                    res = requests.post(f"{BASE_URL}/generate_questions", json={"topic": topic})
                    if res.status_code == 200:
                        data = res.json()
                        st.success("Here are your questions:")
                        for i, q in enumerate(data["questions"], 1):
                            st.write(f"{i}. {q}")
                    else:
                        st.error("❌ Failed to get questions. Check the FastAPI server.")
                except Exception as e:
                    st.error(f"❌ Error: {e}")
