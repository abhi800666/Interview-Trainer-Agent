import json

class QuestionAgent:

    def get_questions(self):

        with open("data/technical_questions.json") as file:
            questions = json.load(file)

        return questions