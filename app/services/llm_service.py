import ollama


def generate_summary(results):

    prompt = f"""
You are an EPR compliance assistant.

Generate ONLY a short compliance summary.

Rules:
- Keep response between 3 and 5 sentences
- Use plain English
- Mention flagged categories only if discrepancy > 5%
- Do NOT generate extra instructions
- Do NOT generate audits or legal analysis
- Do NOT continue beyond the summary

Reconciliation Results:
{results}
"""

    try:

        response = ollama.chat(
            model="phi3",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        print("OLLAMA RESPONSE:", response)

        answer = response["message"]["content"]

        answer = answer.strip()

        if not answer:
            answer = "No summary generated."

        if len(answer) > 1200:
            answer = answer[:1200]

        return answer

    except Exception as e:

        print("LLM ERROR:", str(e))

        return f"LLM Error: {str(e)}"