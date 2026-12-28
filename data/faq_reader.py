
from pathlib import Path


def read_faq(path):
    sections = []

    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({
                "title": line[3:],
                "text": ""
            })

        elif sections and line.strip():
            old = sections[-1]["text"]
            sections[-1]["text"] = (old + " " + line).strip()

    return sections


def search_faq(question, sections):
    question = question.lower().strip()

    for section in sections:
        if question in section["title"].lower():
            return section["text"]

    return "Sorry, I could not find that information."


if __name__ == "__main__":
    sections = read_faq("data/faq.md")

    print("\nWelcome to J.J. College FAQ Chatbot!")
    print("\nAvailable Topics:")

    for number, section in enumerate(sections, start=1):
        print(f"{number}. {section['title']}")

    print("\nYou can ask questions. Type 'exit' to stop.")

    while True:
        question = input("\nAsk your question: ")

        if question.lower().strip() == "exit":
            print("Thank you for using J.J. College FAQ Chatbot!")
            break

        answer = search_faq(question, sections)
        print("\nAnswer:", answer)
