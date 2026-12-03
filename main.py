from agent.llm import ask_llm


def main():

    print("=" * 50)
    print("       AI RESEARCH AGENT")
    print("=" * 50)

    question = input("\nEnter your question: ")

    print("\nThinking...\n")

    try:
        answer = ask_llm(question)

        print("RESEARCH AGENT RESPONSE")
        print("-" * 50)
        print(answer)

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()