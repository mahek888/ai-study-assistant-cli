# MindForge - AI Study Assistant

MindForge is a command-line AI-powered study assistant built using Google's Gemini API. It helps learners understand any topic by generating structured study roadmaps and answering follow-up questions while maintaining conversational context.

---

## Features

* Generate structured study plans for any topic
* Creates exactly 7 learning subtopics
* Organizes topics from Beginner to Advanced level
* Provides concise descriptions for each subtopic
* Supports multi-turn conversations
* Maintains context across follow-up questions
* Tracks the number of questions asked during a session
* Displays a session summary when exiting
* Uses Gemini API through Google AI Studio
* Secure API key management using environment variables

---

## Used

* Python3
* Gemini 2.5 Flash
* Google GenAI SDK
* python-dotenv

---

## Project Structure

```text
mindforge-ai-study-assistant/
│
├── main.py
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
└── screenshots/
    ├── ss1.png
    ├── ss2.png
    └── ss3.png
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/mahek888/ai-study-assistant-cli.git
cd ai-study-assistant-cli
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Create a .env File

Copy the contents of `.env.example` into a new `.env` file.

```env
GEMINI_API_KEY=your_api_key_here
```

Replace `your_api_key_here` with your Gemini API key.

### 4. Run the Application

```bash
python main.py
```

---

## Prompt Engineering Write-Up

### 1. What role did you assign in your system prompt, and why did you choose that framing?

I assigned the role of **MindForge**, an expert tutor and curriculum designer. This framing encourages the model to behave like an educational mentor that creates structured learning roadmaps and provides clear explanations rather than acting as a generic chatbot. The role helps produce responses that are more organized, consistent, and learner-friendly.

### 2. What format did you specify for the study plan output, and how did you enforce it in the prompt?

I required the model to generate a study plan containing exactly seven subtopics arranged in a recommended learning order. Each subtopic had to include a name, a difficulty level (Beginner, Intermediate, or Advanced), and a one-sentence description. This format was enforced through explicit instructions, formatting requirements, and constraints included in the system prompt.

### 3. What happens if you remove the system prompt entirely — how does the output change?

When I removed the system prompt, the model stopped generating a structured study roadmap and instead produced a long general explanation of the topic. The output no longer followed the required format, lacked difficulty levels and ordered subtopics, and behaved more like a generic chatbot response rather than a guided learning plan.

---

## Screenshots

![1](screenshots/ss1.png)

![2](screenshots/ss2.png)

![3](screenshots/ss3.png)

---


