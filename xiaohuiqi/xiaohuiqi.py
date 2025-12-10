import os
from openai import OpenAI

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")

client = OpenAI(api_key=api_key, base_url=base_url)

messages = [
    {"role": "system", "content": "你是一个有用的助手。"}
]

while True:
    
    if len(str(messages)) > 2000:
        summary_prompt = "请用简短的话总结上面的对话内容："
        
        try:
            response = client.chat.completions.create(
                model="ernie-x1.1-preview",
                messages=[
                    {"role": "system", "content": "你是一个总结助手。"},
                    {"role": "user", "content": summary_prompt }
                ],
                max_tokens=300
            )
            
            summary = response.choices[0].message.content
            
            messages = [
                {"role": "system", "content": "你是一个有用的助手。"},
                {"role": "system", "content": f"之前的对话总结：{summary}"}
            ] 
            
         
    
    try:
        response = client.chat.completions.create(
            model="ernie-x1.1-preview",
            messages=messages,
            max_tokens=1000
        )
        
        assistant_reply = response.choices[0].message.content
        print(f"助手: {assistant_reply}")
        
        messages.append({"role": "assistant", "content": assistant_reply})
        