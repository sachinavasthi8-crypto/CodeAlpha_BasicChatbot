import random
import time

# Chatbot ka naam
BOT_NAME = "AlphaBot"

# Predefined responses (rules)
RESPONSES = {
    # Greetings
    "hello": ["Hi there! Kaise ho aap? 😊", "Hello! Main AlphaBot hun, kya haal hai?", "Hey! Namaste! 🙏"],
    "hi": ["Hi! Kya main aapki madad kar sakta hun?", "Hello! Boliye kya chahiye?"],
    "namaste": ["Namaste ji! 🙏 Swaagat hai!", "Namaste! Kaise hain aap?"],
    "hey": ["Hey hey! Kya chal raha hai?", "Hey! Batao kya kaam hai?"],

    # How are you
    "how are you": ["Main bilkul theek hun, shukriya! Aap sunao?", "Main mast hun! Aap kaise hain? 😄"],
    "how r u": ["Main fit hun! Aap bolo?", "Theek thaak! Aap kaise?"],
    "kaise ho": ["Main theek hun! Aap kaise ho? 😊", "Ekdum mast! Shukriya poochne ke liye!"],
    "kya haal": ["Sab badhiya! Aap sunao?", "Mast chal raha hai sab! Aap ka kya haal?"],

    # About bot
    "what is your name": [f"Mera naam {BOT_NAME} hai! 🤖", f"Main hun {BOT_NAME}, aapka AI dost!"],
    "your name": [f"Mera naam {BOT_NAME} hai!", f"Log mujhe {BOT_NAME} kehte hain!"],
    "who are you": [f"Main {BOT_NAME} hun — ek simple rule-based chatbot! 😄", "Main ek AI chatbot hun, CodeAlpha ka!"],
    "tumhara naam": [f"Mera naam {BOT_NAME} hai ji! 🤖"],

    # Time / date
    "time": [f"Abhi main time nahi bata sakta, par aap apne phone pe dekh lo! 📱"],
    "date": ["Aaj ki date apne calendar pe check karo! 📅"],

    # Jokes
    "joke": [
        "Python developer kabhi sad kyun nahi hota? Kyunki uske paas 'exception handling' hoti hai! 😄",
        "Programmer ki girlfriend ne kaha: 'Mujhse pyaar karo!' Programmer ne kaha: 'Error 404 - feelings not found!' 😂",
        "Ek bug doctor ke paas gaya, doctor ne kaha: 'Aap code mein hi rahoge!' 🐛"
    ],
    "funny": ["Haha! Joke sunna chahte ho? 'joke' type karo! 😂"],

    # Help
    "help": [
        "Main in cheezon ke baare mein baat kar sakta hun:\n"
        "• hello/hi/namaste - greet karo\n"
        "• how are you - mera haal poochho\n"
        "• joke - funny joke suno\n"
        "• bye - alvida kaho\n"
        "• about - CodeAlpha ke baare mein"
    ],

    # About CodeAlpha
    "about": ["CodeAlpha ek leading software company hai jo Python, Web Dev aur Data Science mein kaam karti hai! 💻"],
    "codealpha": ["CodeAlpha mein internship bahut achhi hoti hai! Real projects + certificate milta hai! 🎓"],

    # Bye
    "bye": ["Alvida! Milte hain phir! 👋", "Bye bye! Take care! 😊", "Goodbye! Khyal rakhna! 🙏"],
    "goodbye": ["Goodbye! Phir milenge! 👋"],
    "alvida": ["Alvida! Allah Hafiz! 🙏"],
    "exit": ["Theek hai, band karte hain! Phir aana! 👋"],
}

# Default responses jab koi match na ho
DEFAULT_RESPONSES = [
    "Hmm, samjha nahi! Kya aap dobara bol sakte ho? 🤔",
    "Ye meri samajh se bahar hai! 'help' type karo options dekhne ke liye.",
    "Sorry, is baare mein mujhe nahi pata! Kuch aur poochho? 😊",
]

def get_response(user_input):
    """User input ke basis pe response dho"""
    user_input = user_input.lower().strip()

    # Exact match check karo
    if user_input in RESPONSES:
        return random.choice(RESPONSES[user_input])

    # Partial match check karo
    for key in RESPONSES:
        if key in user_input:
            return random.choice(RESPONSES[key])

    # Default response
    return random.choice(DEFAULT_RESPONSES)

def typing_effect(text, delay=0.03):
    """Typing effect se print karo"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def chat():
    print("=" * 50)
    print(f"   🤖 {BOT_NAME} - Aapka AI Dost")
    print("=" * 50)
    typing_effect(f"{BOT_NAME}: Namaste! Main {BOT_NAME} hun. Kaise madad kar sakta hun?")
    typing_effect(f"{BOT_NAME}: ('help' type karo commands dekhne ke liye, 'bye' type karo band karne ke liye)")
    print()

    while True:
        try:
            user_input = input("Aap: ").strip()

            if not user_input:
                print(f"{BOT_NAME}: Kuch toh bolo! 😄")
                continue

            response = get_response(user_input)
            print(f"{BOT_NAME}: ", end="")
            typing_effect(response)
            print()

            # Bye pe band karo
            if any(word in user_input.lower() for word in ["bye", "goodbye", "alvida", "exit"]):
                break

        except KeyboardInterrupt:
            print(f"\n{BOT_NAME}: Achha theek hai, Alvida! 👋")
            break

if __name__ == "__main__":
    chat()
