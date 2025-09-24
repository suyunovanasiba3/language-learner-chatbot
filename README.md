# Language-Learner Chatbot (Uzbek ↔ English)

[![Python](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)\
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A **command-line chatbot** to practice Uzbek–English conversation basics.

## ✨ Features
- Greet, Thanks, and Farewell intents
- Responses in Uzbek & English
- Easy to extend: just edit `data/intents.json`

## 📂 Structure
```
language-learner-chatbot/
 ├─ data/intents.json  # intents and responses
 ├─ src/bot.py         # chatbot script
 └─ README.md
```

## 🚀 Run
```bash
python src/bot.py
```

Example:
```
> salom
Salom! Qandaysiz?
> thanks
You're welcome!
> exit
Bye!
```

## 🔮 Roadmap
- Add more topics (food, travel, study)
- Integrate NLTK/spaCy for smarter NLP
