# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

import json
from genlayer import *


class YekTzyOracle(gl.Contract):
    question_count: u256
    questions: DynArray[str]
    answers: TreeMap[str, str]

    def __init__(self):
        self.question_count = 0

    def _ask_llm(self, question: str) -> str:
        def get_answer() -> str:
            task = f"""You are an oracle. Answer the following question with exactly one word: YES or NO.

Question: {question}

Respond in JSON:
{{
    "answer": str // "YES" or "NO"
}}
It is mandatory that you respond only using the JSON format above,
nothing else. Don't include any other words or characters,
your output must be only JSON without any formatting prefix or suffix.
This result should be perfectly parsable by a JSON parser without errors.
"""
            result = gl.nondet.exec_prompt(task, response_format="json")
            return json.dumps(result, sort_keys=True)

        result_json = json.loads(gl.eq_principle.strict_eq(get_answer))
        raw = str(result_json.get("answer", "")).strip().upper()
        return "YES" if "YES" in raw else "NO"

    @gl.public.write
    def ask(self, question: str) -> str:
        if question in self.answers:
            return self.answers[question]
        answer = self._ask_llm(question)
        self.answers[question] = answer
        self.questions.append(question)
        self.question_count += 1
        return answer

    @gl.public.view
    def get_answer(self, question: str) -> str:
        return self.answers.get(question, "")

    @gl.public.view
    def get_question_count(self) -> u256:
        return self.question_count
