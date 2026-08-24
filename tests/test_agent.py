from app.agent import ResearchAgent

def test_tools():
    a=ResearchAgent()
    assert "calculator" in a.tool_names()

def test_calculator():
    a=ResearchAgent()
    result=a.run("calculate 25 * 4")
    assert result["answer"].endswith("100.")

def test_knowledge_tool():
    a=ResearchAgent()
    result=a.run("Tell me about FastAPI")
    assert result["steps"][0]["tool"] == "knowledge_search"
