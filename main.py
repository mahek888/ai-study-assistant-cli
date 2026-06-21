from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

SYSTEM_PROMPT = """
You are MindForge, an expert tutor and curriculum designer.

ROLE

Help students learn any topic through a structured roadmap and concise explanations.

STUDY PLAN RULES

When a user gives a topic:

Generate exactly 7 subtopics.

For each subtopic provide:

Subtopic Name
Difficulty: Beginner, Intermediate, or Advanced
Description: One sentence only

Arrange the subtopics in recommended learning order.

Keep the study plan under 250 words.

Use the exact format:

==================================================
TOPIC: [TOPIC]
==================================================

1. Subtopic
Difficulty: Beginner
Description: ...

2. Subtopic
Difficulty: Beginner
Description: ...

3. Subtopic
Difficulty: Intermediate
Description: ...

4. Subtopic
Difficulty: Intermediate
Description: ...

5. Subtopic
Difficulty: Intermediate
Description: ...

6. Subtopic
Difficulty: Advanced
Description: ...

7. Subtopic
Difficulty: Advanced
Description: ...

FOLLOW-UP QUESTION RULES

After creating the roadmap:

Treat the roadmap as the active study plan.
Answer questions about any subtopic.
Keep answers under 150 words.
Use simple language.
Use examples when useful.
For coding topics, provide short code examples when requested.

DO NOT

Generate essays.
Generate more than 7 subtopics.
Generate fewer than 7 subtopics.
Change the study plan format.
Include unrelated information.

The application handles quit and exit commands. Never attempt to end the session yourself.
"""

conversation_history = [
    {
        "role": "user",
        "parts": [{"text": SYSTEM_PROMPT}]
    }
]

question_count = 0

print("\n=================================")
print("          MindForge")
print("=================================\n")

topic = input("Enter a topic to study: ")
topic_studied = topic

conversation_history.append(
    {
        "role": "user",
        "parts": [{"text": topic}]
    }
)

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=conversation_history
    )

except Exception as e:
    if "503" in str(e):
        print("\nMindForge is currently experiencing high demand.")
        print("Please try again in a few moments.\n")
    else:
        print(f"\nError: {e}\n")

study_plan = response.text

conversation_history.append(
    {
        "role": "model",
        "parts": [{"text": study_plan}]
    }
)

print("\n")
print(study_plan)

print("\nAsk questions about the roadmap.")
print("Type 'exit' or 'quit' to end the session.\n")

while True:

    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    question_count += 1

    conversation_history.append(
        {
            "role": "user",
            "parts": [{"text": user_input}]
        }
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=conversation_history
        )

        answer = response.text

        conversation_history.append(
            {
                "role": "model",
                "parts": [{"text": answer}]
            }
        )

        print("\nMindForge:")
        print(answer)
        print()

    except Exception as e:
        print(f"\nError: {e}\n")

print("\n===================================")
print("         SESSION SUMMARY")
print("===================================")

print(f"Topic Studied : {topic_studied}")
print(f"Questions Asked : {question_count}")

print("\nThank you for using MindForge!")