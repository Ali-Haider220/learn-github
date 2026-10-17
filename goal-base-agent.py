class GoalAgent:
    def achieve_goal(self, goal):
        if goal == "learn python":
            print("Step 1: Learn variables")
            print("Step 2: Practice Loops")
            print("Step 3: Learn functions")
        elif goal == "prepare for exam":
            print("Step 1: Review syllabus")
            print("Step 2: Revise important topics")
            print("Step 3: Solve past papers")
        else:
            print("Goal not recognized")
            print("Please provide another goal")

agent = GoalAgent()

goal = input("Enter your goal: ").lower()
agent.achieve_goal(goal)