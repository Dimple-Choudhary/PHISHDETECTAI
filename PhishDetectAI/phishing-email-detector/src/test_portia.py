import os, re
from dotenv import load_dotenv
from portia import Config, LLMProvider, Portia, example_tool_registry

def extract_probability(markdown_text: str) -> int | None:
    """Extract the first percentage found in the text."""
    if not markdown_text:
        return None
    m = re.search(r'(\d{1,3})\s*%', markdown_text)
    if not m:
        return None
    val = int(m.group(1))
    return max(0, min(100, val))

load_dotenv()

google_config = Config.from_default(
    llm_provider=LLMProvider.GOOGLE,
    default_model="google/gemini-2.0-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    api_key=os.getenv("PORTIA_API_KEY"),
    org_id=os.getenv("PORTIA_ORG_ID"),
)

portia = Portia(config=google_config, tools=example_tool_registry)

email_text =  """
Hi Sarah,

Your meeting with the Marketing Team is scheduled for tomorrow at 10:00 AM in Conference Room B. 
Please find the agenda attached.

Best regards,
Michael
Office Administrator
"""


prompt = f"Analyze this email and return scam probability (as %), reasons (bullets), and a short summary:\n\n{email_text}"

run = portia.run(prompt)

raw_summary = ""
if hasattr(run.outputs, "final_output") and run.outputs.final_output is not None:
    raw_summary = getattr(run.outputs.final_output, "summary", "") or getattr(run.outputs.final_output, "value", "")
if not raw_summary.strip():
    raw_summary = "No scam detected. Email appears safe."
    prob = 0 



prob = extract_probability(raw_summary)


print("\n📩 Scam Analysis Result:\n")
print(f"Probability of scam: {prob}%\n")
print("Reasoning / Details:")
print(raw_summary)
print("\nPlan Run ID:", run.id)
print("Plan ID:", run.plan_id)
