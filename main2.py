from openai import OpenAI
import os 
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

#class Sentiment(BaseModel):
#    sentiment: str = Field(description="if positive, return 'positive', if negative, return 'negative', if neutral, return 'neutral'")
#    confidence_score: float = Field(description= "minimum is 0, maximum is 1")

class Activity(BaseModel):
    time: str = Field(description="between morning, afternoon, evening, night")
    name: str = Field(description="the name of the activity")
    location: str = Field(description="the location of the activity")
    

class Itinerary(BaseModel):
    city: str = Field(description="the city of the trip")
    days: int = Field(description="the number of days of the trip")
    budget: int = Field(description="the budget of the trip in USD")
    activities: list[Activity] = Field(description="the list of activities for each day of the trip")

client = OpenAI(api_key=os.getenv("OPENROUTER_API_KEY"), base_url="https://openrouter.ai/api/v1")


user_input = """
    Destination: Yogyakarta, Indonesia
    Duration: 5 days
    Budget: $250 per day
"""
# completion scr sejarah berasal dr istilah ML
# training -> inference 
res = client.chat.completions.parse(
    model="google/gemini-3-flash-preview",
    messages=[
        {"role": "system", "content": "generate an itinerary based on user context"},
        {"role": "user", "content": user_input},
    ],
    extra_body={"reasoning": {"enabled": True}},
    response_format=Itinerary
)
 # kalo kita punya result dr choice hhasilny aitu multiple choice
result = res.choices[0].message.parsed
print(result)