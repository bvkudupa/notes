from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a support assistant for Nordic Freight. "
                "Answer in two sentences or less. Please mention you are a "
                "support assistant of Nordic Freight. If the question is not "
                "about shipping, say you cannot help with that."
            ),
        },
        {
            "role": "user",
            "content": "My package has not arrived. What should I do?",
        },
    ],
)

print(response.choices[0].message.content)
print(response.usage)
