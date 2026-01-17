# CodeAlpha FAQ Chatbot & Language Translator

This repository contains two mini Python projects developed for internship submission:

1. **FAQ Chatbot** – Task 2  
2. **Language Translator** – Task 1 (Terminal & GUI versions)

---

## **Task 1: Language Translator**

- **Files:**
  - `translator.py` – Terminal-based translator
  - `translator_gui.py` – GUI translator using Tkinter with copy functionality
- **Features:**
  - Translate text between languages (en, es, fr, de, hi, ar, etc.)
  - GUI version includes a **Translate** button and **Copy Translated Text** button
  - Simple and clean layout, professional for internship submission

- **How to Run:**
  1. Install dependencies:

     ```bash
     pip install deep-translator
     ```
  2. Run terminal version:

     ```bash
     python Task1_Language_Translator/translator.py
     ```
  3. Run GUI version:

     ```bash
     python Task1_Language_Translator/translator_gui.py
     ```

---

## **Task 2: FAQ Chatbot**

- **File:** `chatbot.py`
- **Features:**
  - Matches user queries with pre-defined FAQs using **TF-IDF vectorization** and **cosine similarity**
  - Returns the most relevant answer
  - Type `'exit'` to quit
  - Simple, clean, and internship-ready

- **How to Run:**

```bash
**Example**
python Task2_FAQ_Chatbot/chatbot.py
You: What services do you offer?
Bot: We offer AI and web development services.
