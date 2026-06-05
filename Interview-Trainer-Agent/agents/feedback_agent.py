class FeedbackAgent:

    def evaluate_answer(self, answer):

        score = 85

        feedback = (
            "Good answer. "
            "Try adding practical examples "
            "and real-world implementation details."
        )

        return {
            "score": score,
            "feedback": feedback
        }