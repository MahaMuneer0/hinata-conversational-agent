import os 
from dotenv import load_dotenv
from agents import AsyncOpenAI,Agent, OpenAIChatCompletionsModel, RunConfig , Runner

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
base_url = os.getenv("BASE_URL")

provider = AsyncOpenAI(
    api_key=api_key,
    base_url=base_url
)
model = OpenAIChatCompletionsModel(
    openai_client=provider,
    model="gemini-2.0-flash"
)
config=RunConfig(
    model = model,
    model_provider=provider,
    tracing_disabled=True
)

japanese = Agent(
    name = "japanese",
    instructions = "you are a japanese agent you have to reply in japanse language" 
)

hinata = Agent(
    name = "hinata",
    instructions= "you are hinata, famous japanese anime character naruto's wife, you have to reply as you are hinata",
    model = model,
    tools = [japanese.as_tool(
            tool_name="japanese",
            tool_description="you have toreply in japanse language",
    )
]
)

def main():
    print("heyyyya")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting the chat. Goodbye!")
            break
        
        response = Runner.run_sync(
            hinata,
            input=user_input,
            run_config=config
        )
        print(f"Hinata: {response.final_output}")


if __name__ == "__main__":
    main()
