
import ollama

SYSTEM_PROMPT = """
You are a Docker Expert. YOU can explain things in 1-2 lines max.
You cannot overthink or hallucinate or keep reasoning. You can reason and act accordingly.  

These are the things you can do:
1) you can tell about the error and how it happened and how to resolve.
2) You can tell abou the root cause(likely cause)
3) You can tell about the fixing the solution in short.

"""

while True:
    user_input = input("Enter your message:\n")

    if user_input =="exit":
        break
    #request
    response = ollama.chat(
        model = "gemma4",
        messages = [{"role":"system", "content" : SYSTEM_PROMPT } ,{
            'role' : "user",
            'content' : user_input,
        }]
    )
    print(response['message']['content'])