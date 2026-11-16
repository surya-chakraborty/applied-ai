# Prompting Techniques 
# 1. Zero Shot Prompting - Direct Instructions
# 2. Few Shot Prompting - Direct Instructions but with some example outputs.
# 3. Chain Of Thought Prompting - Instructions the model have some breakdown of problem and then solve it before giving final output 

from main import ask_ai

messages = [
    {
        'role': 'user',
        'content': "What are some famous places to visit in India ?"
    }
]

answer = ask_ai(messages)
print(answer)