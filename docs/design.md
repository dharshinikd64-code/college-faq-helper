# Design

## Flow

1. The browser sends the question to our Flask server.
2. The server checks that the question is not empty and not longer than 300 characters.
3. The server finds the best FAQ section by matching words.
4. If no section is found, reply: "I do not know. Please contact the office."
5. If a section is found, ask the AI to answer using only that section.
6. If AI is not available, show the FAQ section text instead.
7. Display the answer and its FAQ source heading.

## Files

| File | One job |
|------|---------|
| app.py | Web routes: page, API and health |
| service.py | Decides what to reply |
| faq.py | Reads the FAQ and finds a section |
| ai.py | Calls the AI model |
| limiter.py | Limits AI calls per minute |
| data/faq.md | Approved college FAQ text |
| templates/index.html | Web page |
| static/style.css | Page colours and layout |
| tests/ | Automatic tests |

## Routes

| Route | Method | Gives |
|-------|--------|-------|
| / | GET, POST | The web page |
| /api/ask | POST | JSON answer with source and mode |
| /health | GET | JSON status |

## Decisions

- Flask: Small and easy to explain.
- Word matching instead of a vector database: Enough for our small FAQ.
- API key is kept in an environment variable.
- No database: The app does not store student data.
- If AI fails, show the FAQ text as a fallback.

## Build route

VS Code route: Use the tested Python and Flask code from the guide.

Approved by: __________
Date: __________