import json, re, random, os

def load_intents(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def match_intent(text, intents):
    txt = text.strip().lower()
    for name, spec in intents.items():
        for p in spec['patterns']:
            if re.search(r'\b' + re.escape(p.lower()) + r'\b', txt):
                return name
    return None

def main():
    intents_path = os.path.join('data', 'intents.json')
    intents = load_intents(intents_path)
    print('Language-Learner Chatbot (Uz-En). Type "exit" to quit.')
    while True:
        user = input('> ')
        if user.strip().lower() == 'exit':
            print('Bye!')
            break
        intent = match_intent(user, intents)
        if intent:
            print(random.choice(intents[intent]['responses']))
        else:
            print("Kechirasiz, tushunmadim. / Sorry, I didn’t understand.")

if __name__ == '__main__':
    main()
