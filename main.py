# from fastapi import FastAPI
# import pandas as pd
# from pydantic import BaseModel
# import random
# from transformers import pipeline

# app = FastAPI()

# # Load your dataset once
# df = pd.read_csv("D:/edutech/edtech_adaptive_learning_dataset.csv")

# # Input model for form submission
# class form_inp(BaseModel):
#     user_id: int
#     topic: str
#     time_spent: int
#     quiz_score: int
#     preference: str
#     feedback: str
#     rating: int

# # Input model for feedback analysis
# class Feedback(BaseModel):
#     feedback: str

# @app.post("/submit")
# def submittion(data: form_inp):
#     global df
#     new_data = pd.DataFrame([data.dict()])
#     df = pd.concat([df, new_data], ignore_index=True)
#     df.to_csv("D:/edutech/edtech_adaptive_learning_dataset.csv", index=False)
#     return {"message": "Submission received successfully!"}

# @app.get("/")
# def recommend(user_id: int):
#     user = df[df["user_id"] == user_id]

#     if user.empty:
#         return {"message": f"No data found for user_id {user_id}"}

#     visited_topics = set(user["topic"].unique().tolist())
#     all_topics = set(df["topic"].unique().tolist())

#     unvisited_topics = list(all_topics - visited_topics)

#     rec = random.sample(unvisited_topics, k=min(3, len(unvisited_topics)))
#     return {"recommendations": rec}

# @app.post("/feedback")
# def feedback_analysis(fb: Feedback):
#     ml = pipeline("sentiment-analysis")
#     res = ml(fb.feedback)
#     return {"Feedback": res[0]}



from fastapi import FastAPI
import pandas as pd
from pydantic import BaseModel
import random
from transformers import pipeline

app = FastAPI()

# Load your dataset once
df = pd.read_csv("D:/edutech/edtech_adaptive_learning_dataset.csv")

# Input model for form submission
class form_inp(BaseModel):
    user_id: int
    topic: str
    time_spent: int
    quiz_score: int
    preference: str
    feedback: str
    rating: int


# Input model for feedback analysis
class Feedback(BaseModel):
    feedback: str

@app.post("/submit")
def submittion(data: form_inp):
    global df
    new_data = pd.DataFrame([data.dict()])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv("D:/edutech/edtech_adaptive_learning_dataset.csv", index=False)
    return {"message": "Submission received successfully!"}

@app.get("/recommendations/{user_id}")
def recommend(user_id: int):
    user = df[df["user_id"] == user_id]
    if user.empty:
        return {"message": f"No data found for user_id {user_id}"}
    visited_topics = set(user["topic"].unique().tolist())
    all_topics = set(df["topic"].unique().tolist())
    unvisited_topics = list(all_topics - visited_topics)
    rec = random.sample(unvisited_topics, k=min(3, len(unvisited_topics)))
    return {"recommendations": rec}






# Feedback input model
class Feedback(BaseModel):
    user_id: int
    feedback: str

# Sentiment model
sentiment_model = pipeline("sentiment-analysis")

@app.post("/feedback")
def feedback_analysis(fb: Feedback):
    result = sentiment_model(fb.feedback)
    return {"Feedback": result[0]}

@app.get("/get_feedback/{user_id}")
def view_feedback(user_id: int):
    user_feedbacks = df[df["user_id"] == user_id][["topic", "feedback", "rating"]]
    if user_feedbacks.empty:
        return {"message": f"No feedback found for user_id {user_id}"}

    all_feedback = user_feedbacks["feedback"].dropna().tolist()
    if not all_feedback:
        return {"feedback": [], "sentiment": None}

    # Combine all feedback for overall sentiment
    combined_text = " ".join(all_feedback)
    sentiment = sentiment_model(combined_text)[0]["label"]

    return {
        "feedback": all_feedback,
        "sentiment": sentiment
    }

@app.post("/generate_questions")
def ask_llm(data: Topic):
    result = generate_questions(data.topic)
    return {"questions": result}

