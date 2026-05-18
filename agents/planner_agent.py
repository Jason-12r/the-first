class PlannerAgent:
    def run(self, topic):
        print("[PlannerAgent] 拆解研究任务...")
        return {
            "topic": topic,
            "tasks": [
                "数据收集",
                "建立数学模型",
                "仿真验证",
                "论文生成"
            ]
        }