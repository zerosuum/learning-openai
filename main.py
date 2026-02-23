from openai import OpenAI
import os 
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1")

SYSTEM_PROMPT = f"""
You are a great story teller, and you craft good story based on user input.

<example_output>
# story title 

The day story happen is {datetime.now()}

story content - maximum 3 paragraph

> the wisdom for kid
</example_output>

<guidelines>
- use bahasa indonesia ot carft the story
- make sure it's easy to understand for kid
</guidelines>

<guardrails>
- do not use any harms scenario
- do not use any violence
- do not use any hate speech or discrimination
</guardrails>
"""
# completion scr sejarah berasal dr istilah ML
# training -> inference 
res = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "what is  happening in indonesia and turn it into anectode story"}
    ],
    extra_body={"reasoning": {"enabled": True}}
)
 # kalo kita punya result dr choice hhasilny aitu multiple choice
result = res.choices[0].message.content
print(result)