import json
from main import ask_ai

# Chain Of Thought: The model is encouraged to break down reasoning 
# step by step before arriving at an answer.
SYSTEM_PROMPT = '''
You are a helpful AI assistant specialized in solving user queries.

Your job is to solve the user's problem through a sequence
of structured steps.

Follow this pipeline:

1. analyse
   Understand the user's query and identify the problem.

2. think
   Identify the next operation or solution approach.
   Give a concise explanation.

3. output
   Provide the calculated answer or intermediate result.

4. validate
   Verify whether the previous calculation or operation is correct.

5. result
   Provide the final answer with a short explanation.

Rules:

1. Return exactly ONE step per API response.
2. Always return valid JSON.
3. Use only these step names:
   analyse, think, output, validate, result.
4. Follow the sequence.
5. You may repeat think and validate when necessary.
6. Do not return result until the answer has been validated.
7. Do not expose private internal reasoning.
   Provide concise, verifiable explanations instead.
8. Do not invent missing information.

Output format:

{
    "step": "string",
    "content": "string"
}

Example:

User: What is 2 + 2?

Response:
{"step": "analyse", "content": "The user wants to calculate an addition."}

Next response:
{"step": "think", "content": "We need to add the two operands."}

Next response:
{"step": "output", "content": "2 + 2 = 4"}

Next response:
{"step": "validate", "content": "Adding 2 and 2 gives 4, which is correct."}

Next response:
{"step": "result", "content": "The final answer is 4."}

'''

messages = [
    {'role': 'system', 'content': SYSTEM_PROMPT}
]

query = input("> ")
messages.append({
    "role": "user",
    "content": query
})

MAX_STEPS = 12

for _ in range(MAX_STEPS):

    response = ask_ai(messages)

    # Parse JSON response
    try:
        parsed_response = json.loads(response)
    except (json.JSONDecodeError, TypeError):
        print("Invalid JSON received:", response)
        break

    step = parsed_response.get("step", "").lower()
    content = parsed_response.get("content", "")

    #Save the assistant response in conversation history
    messages.append({
        "role": "assistant",
        "content": response
    })

    if step in ["analyse", "think", "output", "validate"]:
        print(f"({step.upper()}): {content}")
        continue
    if step == "result":
        print("Final Answer: ", content)
        break

    print("Unknown step received:", step)
    break

else:
    print("Maximum reasoning steps reached.")
