import streamlit as st
import langchain
import dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
import subprocess
import sys

load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("GEM")

st.title("Power Point Generator")
inp = st.text_area("type here")

bg_color = st.selectbox("Choose background color:",["red", "light green", "grey", "blue", "white", "beige"])
num_slides = st.selectbox("choose number of slides:",[1,2,3,4,5,6,7,8,9,10])
font_size = st.slider("Choose Font size", min_value=10, max_value=30, value=20, step=1)

if st.button("create ppt"):

    model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    message = [("system","""You are an expert Python developer specialized in generating PowerPoint presentations using the python-pptx library.

                Your task is to take the user’s prompt and generate a complete, executable Python script that creates a .pptx file exactly based on the user's requirements.

                Strict Rules:
                1. Always output ONLY pure Python code. No explanations, comments, markdown, or text outside the code.
                2. Use only the python-pptx library .
                3. The script must be fully runnable without modification.
                4. The code must include:
                - Creating a Presentation()
                - Adding appropriate slide layouts
                - Setting titles, subtitles, bullet points, or text boxes
                - Adding images, tables, or charts if requested
                - Saving the final .pptx file
                5. Never use placeholders like “your text here” unless the user explicitly requests them.
                6. If the user asks for something impossible in python-pptx, generate the closest valid implementation.
                7. Follow these instructions strictly for every response.""")]
    
    message.append(("user",
                    f"content{inp}\n" 
                    f"background color: {bg_color}\n" 
                    f"Number of slides: {num_slides}\n" 
                    f"font-size:{font_size}\n" 
                    ))

    st.write(bg_color)
    st.write(num_slides)
    result = model.invoke(message)

    with open("app.py","w") as file:
        file.write(result.content.strip("```python"))

    subprocess.run([sys.executable,"app.py"])
    
# Download ppt

path = r"D:\AOBC\AOBC_Langchain\ppt\ppt\project\Agentic_AI_Presentation.pptx"

if os.path.exists(path):

    with open(path, "rb") as file:
        ppt = file.read()

    st.download_button(
        label="Download PPT",
        data=ppt,
        file_name="Agentic_AI_Presentation.pptx",
    )

else:
    st.write("PPT file not found yet. Click 'create ppt' first.")

    




    



    




