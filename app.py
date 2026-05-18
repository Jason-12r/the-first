from core.orchestrator import ResearchOrchestrator

if __name__ == "__main__":
    topic = "智慧城市交通优化"
    orchestrator = ResearchOrchestrator()
    result = orchestrator.run(topic)

    print("\n========= FINAL RESULT =========\n")
    print(result)