import google.generativeai as genai

# Replace with your actual Gemini API key
genai.configure(api_key="AIzaSyBX6M6CL_Fh1wSCz7OcRq57tW28JNqiKJ4")

model = genai.GenerativeModel(model_name="gemini-1.5-pro-latest")


from backend.scraper import get_college_context

def ask_llm(question, context):
    try:
        prompt = f"Answer the following question:\n{question}"
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"LLM error: {e}"