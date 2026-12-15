from services.config.workout_config import PROMPT


class LLMCoach:
    def __init__(self, groq_client):
        self.client = groq_client
        self.history = []
        self.system_prompt = PROMPT

    def give_feedback(self, event, issue=None):

        prompt = f"Event: {event}"

        if issue:
            prompt += f" Form Issue: {issue}"

        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history[-10:],
            {"role": "user", "content": prompt}
        ]

        try:
            response = self.client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                temperature=0.4,
            )

            feedback = response.choices[0].message.content.strip()

            # Save both user input and AI response
            self.history.append(
                {"role": "user", "content": prompt}
            )

            self.history.append(
                {"role": "assistant", "content": feedback}
            )

            return feedback

        except Exception as e:
            print(f"Groq API Error: {e}")

            return (
                "Keep going! Maintain proper form "
                "and focus on controlled movements."
            )
