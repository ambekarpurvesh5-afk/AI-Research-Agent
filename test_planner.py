from agent.planner import generate_plan

def main():
    print("="*45)
    print("         AI Research Plan")
    print("="*45)
    topic = input("\nEnter your research Topic: ")
    print("Generating research Plan...")
    try:
        plan = generate_plan(topic)
        print("\nResarch Plan")
        print("-"*20)
        print("\nTopic: ",plan.topic)
        print("\nResarch Questions")
        for index,question in enumerate(plan.sub_questions, start=1):
            print(f"{index}: {question}")
        print("\nResarch Strategy: ",plan.sub_strategy)
    except Exception as error:
        print("\nPlanner error: ",error)

if __name__ == "__main__":
    main()