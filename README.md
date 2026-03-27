# 🧫 Antibiotic Resistance Analyzer  
### *Where microbiology meets data science*

---

## 🌱 The Idea

I’ve always been fascinated by something invisible.

Microbes.

More than half of the human body is made of microbes, meaning we are literally walking microbes. It shapes our lives in ways we don’t always see, but one thing about them is becoming impossible to ignore:

**They are learning how to survive us.**

Antibiotic resistance is one of the biggest challenges in modern biology. Bacteria are evolving, adapting, and in many cases, becoming stronger than the drugs designed to kill them.

So, out of curiosity, I tried to understand them using code.

This project is my first step toward answering that.

---

## 🔬 What This Project Does 

This project takes data about bacteria and antibiotics, and turns it into something we can **see and understand**.

Instead of raw numbers, it tells a story through patterns.

### 1. 📊 Resistance Distribution  
It shows how many bacteria fall into:
- Low resistance  
- Medium resistance  
- High resistance  

👉 This answers: *“How serious is the resistance problem overall?”*

---

### 2. 🧪 Resistance Patterns per Antibiotic  
It breaks things down further:
- Which antibiotics are facing the most resistance?
- Which ones are still effective?

👉 This answers: *“Which drugs are losing the fight?”*

---

### 3. 📈 Resistance Score (Predictive Insight)  
I introduced a simple scoring system:

- Low → 1  
- Medium → 2  
- High → 3  

This allows us to:
- Rank antibiotics  
- Identify the most problematic ones  

👉 This answers: *“Where should we focus attention?”*

---

## 🧠 Why This Matters

Even without deep biology knowledge, the idea is simple:

- If resistance is **high**, treatments become less effective  
- If patterns are **tracked**, we can respond better  
- If data is **understood**, decisions improve  

This project is a small example of how **data + biology** can work together to reveal insights that are otherwise hidden.

---

## ⚙️ How It Works

Behind the scenes:

- Python processes the dataset  
- Pandas organizes the data  
- Seaborn & Matplotlib visualize patterns  
- Outputs are saved as clean charts  

Everything runs in a few seconds.

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python main.py

## 📁 Output

The project generates:

- resistance_distribution.png  
- resistance_pattern.png  
- average_resistance_score.png  
