# 🧠 Task 06 – AI Street Interview using Claude.ai (Student Performance Dataset)

This repository documents my work for **Research Task 06** under Syracuse University OPT STEM research participation. The goal was to simulate a **“Deep Fake” or AI Street Interview** using insights from Task 05, where I explored descriptive statistics from the *Student Performance* dataset. This time, I transformed that insight into a conversational Q&A format and generated an **AI audio interview**.

---

## 🎯 Objective

- Convert statistical insights into a natural **interview-style script**
- Use a **text-to-speech (TTS)** engine to generate an audio file that mimics a street interview with Claude.ai
- Practice translating analytics into plain-language explanations for public communication

---

## 🗂️ Repo Structure

```
├── generate_interview_audio.py     
├── interview_script.md             
├── interview_audio.wav             
├── requirements.txt                
├── .gitignore
└── README.md                       
```

---

## 📝 Interview Script Summary

The script contains 9 questions derived from Task 05's analysis on:

- Average and variation in scores across Math, Reading, Writing
- Gender-wise and parental education-based performance
- Impact of test preparation course
- Distribution of low-scoring students

The conversation was narrated using Claude.ai, in a light and engaging tone.

> 📄 View it here: [interview_script.md](./interview_script.md)

---

## 🔊 Audio Generation

I used the `pyttsx3` library to convert the script into a `.wav` file:

- Customized **voice type** (female)
- Adjusted **speech rate**
- Output stored as `interview_audio.wav`

To regenerate the audio:

```bash
python generate_interview_audio.py
```

> 🔈 Final Output: [interview_audio.wav](./interview_audio.wav)

---

## 💡 Tools & Libraries

- **[Claude.ai](https://claude.ai)** — used to answer questions in natural language
- **Python 3.13**
- `pyttsx3` — text-to-speech conversion

Install dependencies using:

```bash
pip install -r requirements.txt
```

---

## 📌 Reflections

This task helped me:
- Practice **communicating data-driven insights** in a conversational style
- Gain hands-on experience with **text-to-speech conversion**
- Understand how AI voices can present **educational content in engaging formats**

---

## 📎 References

- Dataset: *Student Performance Data* (from Task 05)
- Sample Reference: [SU AI Street Interview - YouTube](https://www.youtube.com/watch?v=gcZwE5cM4xs)

---

## 👤 Author

**Harika Gangu**  
Syracuse University  
OPT STEM Research – Task 06  
August 2025