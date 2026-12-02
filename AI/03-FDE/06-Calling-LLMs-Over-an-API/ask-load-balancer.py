from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {
            "role": "user",
            "content": "In one sentence, what does a load balancer do?",
        }
    ],
)

print(response.choices[0].message.content)
print(response.usage.total_tokens)
