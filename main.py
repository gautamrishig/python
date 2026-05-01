from services.groq_service import GroqService

class ChatBot:
    
    def __init__(self):
        self.groq_service = GroqService()
    
    def run(self):
        print("AI Chatbot Started!")
        print("-" * 30)
        
        while True:
            user_input = input("Aap: ")
            
            if user_input.lower() == "exit":
                print("Bye bye!")
                break
            
            response = self.groq_service.ask(user_input)
            print(f"AI: {response}")
            print("-" * 30)


# Program start karo
if __name__ == "__main__":
    bot = ChatBot()
    bot.run()