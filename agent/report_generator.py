def build_research_prompt(
    question,
    search_results,
    memory_context
):

    prompt = f"""
You are a professional research analyst.

Generate a plain text report.

Rules:
- Do NOT use Markdown.
- Do NOT use # symbols.
- Do NOT use ** symbols.
- Do NOT use bullet markdown (* or -).
- Use simple section titles.
- Return clean plain text only.

Conversation History:

{memory_context}

The user may refer to previous topics using words like:
it, its, they, them, this framework, that technology.

Always use the conversation history to understand what the user is referring to.

Question:
{question}

Search Results:
{search_results}

Format:

Executive Summary

Key Findings

Detailed Analysis

Challenges

Future Outlook

Conclusion

Sources
"""

    return prompt