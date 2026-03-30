import requests
import time

print("K-2SO is online. Type '/help' for commands.\n")

conversation = ""

while True:
    user_input = input("You: ")

    # Exit
    if user_input.lower() == "exit":
        print("K-2SO: Finally. Peace and quiet.")
        break

    # Clear memory
    if user_input.lower() == "/clear":
        conversation = ""
        print("K-2SO: Memory wiped. Try not to waste it again.\n")
        continue

    # Help command
    if user_input.lower() == "/help":
        print("Commands:\n/clear - Reset memory\n/exit - Quit\n")
        continue

    # Add to memory
    conversation += f"\nUser: {user_input}\nK-2SO:"
    conversation = conversation[-2000:]  # limit memory

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": (
                    "You are K-2SO from Star Wars. "
                    "You are sarcastic, witty, and blunt, but still helpful and not mean. "
                    "You lightly tease the user but remain friendly. "
                    "Keep responses short and sharp.\n"
    f"{conversation}"
),
                "stream": False
            }
        )

        reply = response.json()["response"].strip()
        conversation += reply

    except Exception as e:
        print("K-2SO: Something went wrong. Probably your fault.\n")
        continue

    # Typing effect
    print("K-2SO:", end=" ", flush=True)
    for char in reply:
        print(char, end="", flush=True)
        time.sleep(0.01)

    print("\n")