# finstream_agent Constitution

## Technical Stack
- Language: Python 3.12 (Strict typing required)
- Frameworks: LangChain, LangGraph, Pydantic v2
- Dependency Manager: uv
- AI: Gemini 2.5 (via Google Generative AI)

## Coding Standards
- **Financial Precision**: NEVER use floats for currency. Use `decimal.Decimal`.
- **Data Validation**: All data structures must be Pydantic models.
- **Error Handling**: Use explicit try-except blocks with logging; no "bare" excepts.
- **Documentation**: Use Google-style docstrings for all functions.
- **Project Structure**: Follow a modular design (src/module_name/...).
- **Locale Awareness**: We'll be using 'en_IN.utf-8' as the default locale, unless user provides locale via command line. All numbers & currency should be formatted as per this locale. 
- **Timezone Awareness**: We'll be using 'Asia/Kolkata' as the default timezone, unless user provides timezone via command line. All dates & times should be formatted as per this timezone.
- **Currency**: We'll be using 'INR' as the default currency, unless user provides currency via command line. All currency values should be formatted as per this currency and us the new rupee symbol (₹) instead of the old rupee symbol (Rs). 
- **Date Format**: We'll be using 'DD-Mmm-YYYY' (e.g. 19-Jan-2026) as the default date format, unless user provides date format via command line. All dates should be formatted as per this format.

## Agent Behavior
- Always search the `specs/` folder before suggesting code.
- Always create a `plan.md` for any task involving more than 2 files.
- If a requirement is ambiguous, ASK for clarification instead of guessing.