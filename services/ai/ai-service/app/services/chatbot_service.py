from app.core.openai_client import openai_client
from app.core.config import settings
from app.services.retriever_hybrid import hybrid_retriever
from app.services.retriever_graph import graph_retriever
from typing import List


class ChatbotService:
    def __init__(self):
        self.llm = openai_client
        self.hybrid = hybrid_retriever
        self.graph = graph_retriever

    async def chat(self, user_id: str, message: str, history: List[dict] = None):
        # retrieve semantic contexts
        contexts = await self.hybrid.retrieve(message, top_k=5)
        # optionally enrich from graph (placeholder)
        # build prompt
        context_texts = []
        for c in contexts:
            payload = c.get("payload") or {}
            context_texts.append(payload.get("text") or str(payload))

        prompt = "".join([f"Context: {t}\n" for t in context_texts]) + f"\nUser: {message}\nAnswer concisely."
        answer = await self.llm.completion(model=settings.COMPLETION_MODEL, prompt=prompt)
        return {"reply": answer, "sources": contexts}


chatbot_service = ChatbotService()
