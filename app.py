from flask import Flask, render_template, send_file, request
from dotenv import load_dotenv
from openai import OpenAI  # type: ignore[import]
from memory.memory import (create_table, save_conversation, get_recent_conversations)  # type: ignore[import]
from tools.search_tool import search_web  # type: ignore[import]
from agent.research_agent import should_search  # type: ignore[import]
from agent.report_generator import build_research_prompt  # type: ignore[import]
from utils.pdf_generator import create_pdf_report  # type: ignore[import]
import os


load_dotenv()

app = Flask(__name__)

create_table()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():

    history = get_recent_conversations()

    memory_context = ""

    for question, answer, timestamp in history:
        memory_context += f"User: {question}\nAssistant: {answer}\n"

    question = request.form["question"]

    if should_search(question):
        search_results = search_web(question)
    else:
        search_results = ""

    prompt = build_research_prompt(
    question,
    search_results,
    memory_context
    )

    response = client.chat.completions.create(
        model="qwen/qwen3-32b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    
    answer = response.choices[0].message.content

    create_pdf_report(answer)

    save_conversation(question, answer)

    return render_template(
        "index.html",
        answer=answer
    )

@app.route("/download_pdf")
def download_report():
    
    

    return send_file(
        "reports/research_report.pdf",
        as_attachment=True
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)