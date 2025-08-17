import os, json
from typing import Dict

class LLMClient:
    def __init__(self, backend="openai"):
        self.backend = backend
        # TODO: 初始化 OpenAI / Anthropic / vLLM / Ollama 客户端

    def json_completion(self, system: str, user: str) -> Dict:
        # TODO: 用 response_format=json_object / JSON schema
        # 失败时：返回可解析错误并在上层触发“提示纠错→重试”
        raise NotImplementedError
