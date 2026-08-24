import ast, math, os, re
from dataclasses import dataclass

@dataclass
class Tool:
    name: str
    description: str

class ResearchAgent:
    def __init__(self):
        self.tools=[
            Tool("calculator","Calculate a basic arithmetic expression."),
            Tool("knowledge_search","Search the local project knowledge base."),
        ]
        self.knowledge={
            "fastapi":"FastAPI is a Python web framework for building APIs using type hints and ASGI.",
            "django":"Django is a batteries-included Python web framework with ORM, routing, templates and an admin interface.",
            "rest":"REST APIs commonly use HTTP methods such as GET, POST, PUT and DELETE."
        }

    def tool_names(self):
        return [t.name for t in self.tools]

    def calculator(self, expression):
        allowed={k:getattr(math,k) for k in ["sqrt","ceil","floor"]}
        tree=ast.parse(expression,mode="eval")
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id not in allowed:
                raise ValueError("Unsupported name")
            if isinstance(node, (ast.Call, ast.Attribute, ast.Subscript)):
                raise ValueError("Unsupported expression")
        return eval(compile(tree,"","eval"),{"__builtins__":{}},allowed)

    def knowledge_search(self, query):
        q=query.lower()
        return [f"{k}: {v}" for k,v in self.knowledge.items() if k in q or any(w in v.lower() for w in q.split())][:3]

    def run(self, question):
        # Safe deterministic agent loop: choose a tool based on intent.
        q=question.lower()
        steps=[]
        if any(op in q for op in ["calculate","what is","compute"]) and re.search(r"\d",q):
            expr=re.sub(r"[^0-9+\-*/(). ]","",q)
            if expr.strip():
                result=self.calculator(expr)
                steps.append({"tool":"calculator","input":expr,"output":result})
                return {"question":question,"plan":"Use calculator tool","steps":steps,
                        "answer":f"The calculated result is {result}."}

        results=self.knowledge_search(question)
        steps.append({"tool":"knowledge_search","input":question,"output":results})
        if results:
            return {"question":question,"plan":"Search knowledge base and synthesize",
                    "steps":steps,
                    "answer":"Relevant findings:\n- " + "\n- ".join(results)}
        return {"question":question,"plan":"No matching local tool data",
                "steps":steps,
                "answer":"I could not find enough information in the local knowledge base."}
