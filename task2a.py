def course_bot():
    print("--- AIU  AI Assistant ---")
    print("Hello! I'm your AI Course Bot. How can I help you today?")
    print("(Type 'exit' to quit)\n")

    while True:
        
        user_input = input("You: ").lower()

        
        if "exit" in user_input or "bye" in user_input:
            print("Bot: Goodbye! Good luck with your studies.")
            break

        
        elif any(word in user_input for word in ["hi", "hello", "hey"]):
            print("Bot: Hello there! I can help you with syllabus info, deadlines, or grading policies.")

        
        elif "learn" in user_input or "syllabus" in user_input:
            print("Bot: This course covers Neural Networks, Ethics in AI, and Python for Data Science.")

    
        elif "deadline" in user_input or "due" in user_input:
            print("Bot: Your 'Introduction to ML' project is due next Friday by 11:59 PM.")

        
        elif "grade" in user_input or "mark" in user_input:
            print("Bot: The course is weighted: 40% Projects, 20% Quizzes, and 40% Final Exam.")


        else:
            print("Bot: I'm sorry, I don't quite understand. Could you ask about the syllabus, deadlines, or grading?")

if __name__ == "__main__":
    course_bot()