# agent.py - MasterAgent + SpecializedAgent + TesterAgent
from typing import List, Dict
from .llm import LLMClient
from .storage import save_state, load_state

class Task:
    def __init__(self, id:int, title:str):
        self.id = id
        self.title = title
        self.status = "pending"
        self.result = None

class MasterAgent:
    def __init__(self, llm:LLMClient):
        self.llm = llm

    def plan(self, user_request: str) -> List[Task]:
        prompt = f"Desglosa en tareas concretas y numeradas: {user_request}\nRespuesta en lista separada por lineas."
        resp = self.llm.generate(prompt)
        lines = [l.strip() for l in resp.splitlines() if l.strip()]
        tasks = []
        for i,l in enumerate(lines, start=1):
            tasks.append(Task(i,l))
        return tasks

    def orchestrate(self, user_request: str) -> Dict:
        state = load_state()
        tasks = self.plan(user_request)
        state['last_request'] = user_request
        state['tasks'] = [{"id":t.id,"title":t.title,"status":t.status} for t in tasks]
        save_state(state)

        # assign tasks to specialized agents
        for t in tasks:
            spec = SpecializedAgent(self.llm, role_hint=t.title)
            result = spec.execute(t.title)
            t.status = "done" if "RESULT: done" in result else "error"
            t.result = result
            # update state
            state['tasks'][t.id-1]['status'] = t.status
            state['tasks'][t.id-1]['result'] = t.result
            save_state(state)

        # run tests
        tester = TesterAgent(self.llm)
        test_result = tester.test("testea la app, segunda ejecución")
        state['tests'] = test_result
        save_state(state)

        # if test_result indicates error -> return summary for Master to create new task
        if "ERROR" in test_result:
            followup_prompt = f"Se han detectado errores: {test_result}. Genera tareas de corrección."
            new_tasks = self.plan(followup_prompt)
            state['hotfix_tasks'] = [{"id":t.id,"title":t.title} for t in new_tasks]
            save_state(state)
            return {"status":"tests_failed","test_result":test_result,"hotfix_tasks":[t.title for t in new_tasks]}

        return {"status":"ok","test_result":test_result,"tasks":[{"title":t.title,"result":t.result} for t in tasks]}

class SpecializedAgent:
    def __init__(self, llm:LLMClient, role_hint:str="general"):
        self.llm = llm
        self.role_hint = role_hint

    def execute(self, task_description:str) -> str:
        prompt = f"Ejecuta la tarea: {task_description}. Devuelve RESULT: done or ERROR: and details."
        return self.llm.generate(prompt)

class TesterAgent:
    def __init__(self, llm:LLMClient):
        self.llm = llm

    def test(self, context:str) -> str:
        prompt = f"Testea la app: {context}."
        return self.llm.generate(prompt)
