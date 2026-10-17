class StudyAgent:
    def __init__(self, student_name):
        self.student_name = student_name

    def observe(self, score):
        print("Student:", self.student_name)
        print("Quiz score:", score)

        if score < 50:
            self.act("Revise basic concepts")
        elif score < 80:
            self.act("Practice more questions")
        else:
            self.act("Move to the next topic")

        def act(self, recommendation):
            