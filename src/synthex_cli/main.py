# main.py - CLI con Typer
import typer
from .llm import DummyLLM
from .agent import MasterAgent

app = typer.Typer()

@app.command()
def plan(request: str):
    """Ejecuta el flujo: master -> specialized agents -> tester"""
    print(f"Solicitud: {request}\n")
    llm = DummyLLM()
    master = MasterAgent(llm)
    summary = master.orchestrate(request)
    print("=== Resultado ===")
    import json; print(json.dumps(summary, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    app()
