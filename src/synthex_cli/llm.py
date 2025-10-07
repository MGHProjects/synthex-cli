# llm.py - interfaz y dummy client
from typing import Any

class LLMClient:
    """Interfaz: implementa generate(prompt)->str"""
    def generate(self, prompt: str, max_tokens: int = 512) -> str:
        raise NotImplementedError

class DummyLLM(LLMClient):
    """LLM de pruebas: responde de forma determinista según el prompt"""
    def generate(self, prompt: str, max_tokens: int = 512) -> str:
        p = prompt.lower()
        # Master: genera lista de tareas
        if "genera una lista de tareas" in p or "desglosa en tareas" in p:
            return (
                "1) Crear estructura del proyecto\n"
                "2) Implementar API básica (endpoints CRUD)\n"
                "3) Añadir Dockerfile y docker-compose\n"
                "4) Crear tests básicos\n"
            )
        # Agent ejecutor: simula ejecución
        if "ejecuta la tarea" in p or "implementa" in p:
            return "RESULT: done\nDetalles: archivo creado /commit simulated"
        # Tester: simula error o ok
        if "testea la app" in p or "test" in p:
            # simula que la segunda ejecución devuelve fallo la primera vez
            if "primera ejecución" in p:
                return "ERROR: endpoint /users falta campo email"
            return "OK: todos los tests pasan"
        # fallback
        return "Echo: " + prompt[:200]
