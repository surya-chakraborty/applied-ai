from main import ask_ai

messages = [
    {
        "role": "user",
        "content": '''
        Input: I really enjoyed using this application.
        what will be the output of the sentence above ?

        Try to ansswer the query by following the format shown in the examples below.
        Examples :
        Input: I love this product.
        Output: Positive

        Input: This is the worst experience ever.
        Output: Negative

        Input: The product arrived yesterday.
        Output: Neutral

        Input: I really enjoyed using this application.
        Expected Output:
        '''
    }
]

response = ask_ai(messages)
print(response)