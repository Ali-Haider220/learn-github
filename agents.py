class StudyAgent:
    def __init__(self, student_name):
        self.student_name = student_name

    def observe(self, score):
        print("Student:", self.student_name)
        print("Quiz score:", score)

        if score < 50:
            self.act("Revise basic concepts")
        elif score >= 60 and score < 70:
            self.act("New Rule")
        elif score < 80:
            self.act("Practice more questions")
        else:
            self.act("Move to the next topic")

        self.grade(score)

    def act(self, recommendation):
        print("Agent's action:", recommendation)

    def grade(self, score):
        if score >= 85:
            grade1 = 'A'
        else:
            grade1 = "No grade... :-)"
        print(grade1)

# create an agent
agent = StudyAgent("Ali")

# Observe the student's performance
agent.observe(65)
