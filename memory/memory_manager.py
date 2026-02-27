class InterviewMemory:

    def __init__(self):
        self.summary = ""

    def update(self, question, answer, summary_updater):
        self.summary = summary_updater(self.summary, question, answer)

    def get(self):
        return self.summary