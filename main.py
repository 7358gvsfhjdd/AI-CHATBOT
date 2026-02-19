#https://platform.openai.com/api-keys

from openai import OpenAI

key = "sk-proj-VQsydctp1UMWeWFbMZAP1bJUI66vRDG-3nYTGZG-m9iHHrKGCe3KGrXCtiZBpeD2QvLZF3nrrT3B1bkFJkD-sG_W_nKmQxXi1PN2fcvfgvFeVb1PLz5C7j2HQRPyks6das0xhG×2BхNHØzPLIQMQTdmszUA"

message = []

client = OpenAI(
    api_key=key,
    )

def completion(message):
    global messages
    message.append(
        {
            "role":"user",
            "content":"message"
        }
    )
    
    chat_completion = client.chat.completions.create(message=messages,
                                                    model="gpt-4o",)
    
    #print(chat_completion)
    message = {
        "role" : "assistant",
        "content": chat_completion.choices[0].message.content
    }
    messages.append(message)
    print(f"Jarvis: {message ["content"]}")
    
    

if __name__ == "__main__":
    print(f"Jarvis : Hi I am Jarvis, How are you?\n")
    while True:
        user_question = input()
        print(f"User: {user_question}")
        completion(user_question)
    