from ollama import chat, ChatResponse


response:ChatResponse = chat(
    model="deepseek-r1:8b",
    messages=[
        {
            'role': 'system',
            'content': 'what is a jet engine?'
        },
    ]
)

print(response['message']['content'])
print(response.message.content)