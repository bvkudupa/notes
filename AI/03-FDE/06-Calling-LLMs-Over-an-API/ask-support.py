from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {
            "role": "user",
            "content": "My package has not arrived. What should I do?",
        }
    ],
)

print(response.choices[0].message.content)
print(response.usage)
