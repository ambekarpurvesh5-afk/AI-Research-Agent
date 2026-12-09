from agent.planner import generate_plan
from agent.loop import run_agent
from tools.notes import save_notes, get_notes

def main():

    print("=" * 50)
    print("       AI RESEARCH AGENT")
    print("=" * 50)

    topic = input("\nEnter your Research Topic: ").strip()

    if not topic:
        print("Please enter your research topic.")
        return

    try:
       print("[PHASE 3] Generating Research Plan...")
       plan = generate_plan(topic)
       print("\n"+"="*30)
       print("      Research Plan")
       print("="*30)
       print("\nTopic: ",plan.topic)
       print("\nSub Question: ")
       for index,question in enumerate(plan.sub_questions,start=1):
           print(f"{index}.{question}")
       print("\nResarch Strategy: ",plan.research_strategy)

       print("[phase 4] Starting autonomous Researching..")
       result = run_agent(plan)
       #Displaying the result
       print("\n"+"="*30)
       print("Research Result")
       print("="*30)
       for index,item in enumerate(result,start=1):
           print(f"\nQuestion {index}:")
           print("Finding: ",item["result"])
           print("-"*30)
       print("\n"+"="*30)
       print("      Saved Research Notes")
       print("="*30)
       notes = get_notes()
       if notes:
           for index, note in enumerate(notes,start=1):
               print(f"\nNotes: {index}",note)
       else :
           print("\nNo Research notes were saved.")
       print("\n"+"="*30)
       print("      Research Completed")
       print("="*30)

    except Exception as e:
        print(f"[MAIN Error]: {e}")


if __name__ == "__main__":
    main()