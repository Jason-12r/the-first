from agents.planner_agent import PlannerAgent
from agents.retriever_agent import RetrieverAgent
from agents.modeling_agent import ModelingAgent
from agents.code_agent import CodeAgent
from agents.reviewer_agent import ReviewerAgent
from agents.paper_agent import PaperAgent

class ResearchOrchestrator:
    def __init__(self):
        self.planner = PlannerAgent()
        self.retriever = RetrieverAgent()
        self.modeler = ModelingAgent()
        self.coder = CodeAgent()
        self.reviewer = ReviewerAgent()
        self.paper = PaperAgent()

    def run(self, topic):
        plan = self.planner.run(topic)
        docs = self.retriever.run(plan)
        model = self.modeler.run(docs)
        code = self.coder.run(model)
        reviewed = self.reviewer.run(code)
        paper = self.paper.run(reviewed)

        return paper