# Artificial intelligence (AI) is technology that lets computers perform tasks that usually require human abilities, such as understanding language, recognizing images, or finding patterns.
# An AI agent is a system that can take in information, choose actions, and carry them out to work toward a goal. Some agents can use tools or take several steps on their own.
# A chatbot mainly responds to messages in a conversation. An AI agent may also take actions—such as searching for information or updating a file—to complete a task. Some chatbots have agent-like abilities, so the distinction depends on what the system can do.
# Autonomous decision-making means a system chooses what to do without a person directing every individual step. The system still follows its design and rules, and people may set limits or review its actionsdef student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    # Added feature 1: Library information
    elif "library" in question:
        return "Please check the college notice board for library hours."

    # Added feature 2: Holiday information
    elif "holiday" in question:
        return "Please check the college calendar for holiday information."

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")
print("Type 'exit' to stop.")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)

