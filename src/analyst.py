import dotenv,os
from google import genai
from src import tools
from src.config import MERIDIAN_10K_PATH


SYSTEM_INSTRUCTION = (
    "You are an internal capital markets research assistant. "
    "Answer only from the provided filing and cite [meridian_fy2025_10k.md]. "
    "For any financial ratio, you MUST call the provided calculator tools — "
    "never compute ratios in your head."
)
RATIO_TOOLS = [
    tools.gross_margin,
    tools.operating_margin,
    tools.debt_to_equity,
    tools.current_ratio,
    tools.return_on_equity,
]

def initialize():
    dotenv.load_dotenv()
    model = os.getenv("GEMINI_MODEL","gemini-3.5-flash-lite")
    client = genai.Client()
    return client,model

def ask(question:str):
    client,model = initialize()
    filing_text = MERIDIAN_10K_PATH.read_text(encoding="utf-8")
    #print(filing_text)
    response = client.models.generate_content(
        model=model,
        contents=f"filling:\n{filing_text}\n\nQuestion: {question}",
        config=genai.types.GenerateContentConfig(
            tools=RATIO_TOOLS,
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.0

        ),
    )
    tool_calls = []
    for content in response.automatic_function_calling_history or []:
        for part in content.parts or []:
            if part.function_call:
                tool_calls.append(
                    {
                        "name": part.function_call.name,
                        "args": dict(part.function_call.args),
                    }
                )
    return {"answer": response.text, "tool_calls": tool_calls}


if __name__ == "__main__":
    result = ask("What was Meridian's gross margin and operating margin in FY2025?")
    print("Tool calls:", result["tool_calls"])
    print("\nAnswer:\n", result["answer"])

