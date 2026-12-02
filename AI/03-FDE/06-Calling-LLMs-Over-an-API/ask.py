from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="deepseek-v4-flash",
    messages=[
        {
            "role": "user",
            "content": (
                "A junior engineer asks: what is the difference between "
                "a container and a virtual machine? Answer in three sentences."
            ),
        }
    ],
)

print(response.choices[0].message.content)
print(response.usage)
