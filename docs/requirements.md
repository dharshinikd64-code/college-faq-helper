# Requirements

| ID | Requirement | Pass test |
|----|-------------|-----------|
| R1 | A student can type a question on a web page. Empty questions and questions longer than 300 characters must be refused. | Empty input shows a message. 301 characters show a message. |
| R2 | A question covered by the FAQ is answered using the correct FAQ section. | "When does the library open?" shows the answer and "Library timings" heading. |
| R3 | A question not covered by the FAQ gets "I do not know. Please contact the office." | "Who won the cricket match?" gets that exact reply. |
| R4 | If the AI cannot be used, the app shows the FAQ text itself. | Remove the API key. The FAQ text still appears. |
| R5 | The API key is never stored in code or uploaded to GitHub. | Search the repository. No real API key is found. |
| R6 | A health page shows that the app is running. | `/health` returns status `ok`. |

## User stories

- As a student, I want quick answers so that I do not need to visit the college office.
- As office staff, I want answers only from our FAQ so that college rules stay correct.
- As a student, I want to see the source section so that I can trust the answer.

Approved by: __________
Date: __________