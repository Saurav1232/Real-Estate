from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

with open("prompts/real_estate_pr.txt", "r") as f:
    base_prompt = f.read()

filled_prompt = base_prompt.format(
    company_name="ABC Realty",
    company_type="Real Estate Developer",
    project_name="Green Heights",
    project_location="Noida Extension, Uttar Pradesh",
    property_type="Residential Apartments",
    announcement_type="Project Launch",
    project_size="500 units",
    price_range="INR 65 Lakhs onwards",
    rera_number="UPRERA123456",
    usp="Modern amenities, green spaces, metro connectivity"
)

response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[
        {"role": "system", "content": "You are a professional PR writer."},
        {"role": "user", "content": filled_prompt}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
