import string
import difflib




class StudyBot:
    def get_reply(self,message):
        message =message.lower()
        for mark in string.punctuation:
            message = message.replace(mark, "")
        known =["hello", "hi", "hey", "python", "name", "goodbye"]
        words = set()
        for word in message.split():
            match = difflib.get_close_matches(word, known, n=1, cutoff=0.8)
            if match:
                words.add(match[0])
            else:
                words.add(word)
        words= set(message.split())
        if words & {"hello", "hi","hey"}:
            return "Hi, how I can help you"
        elif "name" in words:
            return "I am a studyBot"
        elif "python" in words:
            return "Python is a great language to learn"
        elif words & {"bye", "goodbye"}:
            return "Goodbye is easy: just type bye"
        else: 
            return"Sorry, I dont understand yet"

    
bot = StudyBot()  
while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bot: Goodbye!")
        break
    print("Bot:", bot.get_reply(user))

