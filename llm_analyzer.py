import os
import json
from typing import List

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from models import FileAnalysis, ProjectAnalysis, ProjectSummary
from token_counter import count_tokens


class CodebaseAnalyzer:

    def __init__(self):
        # OpenAI
        # self.llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

        # Antropic
        self.llm = ChatAnthropic(model="claude-haiku-4-5-20251001", temperature=0)

        self.file_llm = self.llm.with_structured_output(FileAnalysis)

    def analyze_chunk(self, chunk):

        prompt = f"""
You are an expert software architect.

Analyze this Java/Spring Boot source code.

Return:

- class_name
- purpose
- key_methods
- dependencies
- complexity_notes
- noteworthy_aspects

Return structured JSON only.

File:
{chunk["file_path"]}

Code:
{chunk["content"]}
"""

        input_tokens = count_tokens(prompt)

        result = self.file_llm.invoke(prompt)
        result.file_path = chunk["file_path"]
        
        output_text = result.model_dump_json()
        output_tokens = count_tokens(output_text)

        return {
        "analysis": result,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens
        }

    def merge_file_results(self, analyses: List[FileAnalysis]):

        merged = {}

        for analysis in analyses:

            path = analysis.file_path

            if path not in merged:
                merged[path] = analysis

            else:
                merged[path].key_methods.extend(analysis.key_methods)

                merged[path].dependencies = list(
                    set(merged[path].dependencies + analysis.dependencies)
                )

                merged[path].noteworthy_aspects.extend(analysis.noteworthy_aspects)

        return list(merged.values())

    def create_project_summary(self, file_analyses):

        project_name=os.getenv("GIT_FOLDER")
        summary_text = ""


        for item in file_analyses:
            summary_text += f"""
File: {item.file_path}
Purpose: {item.purpose[:200]}
Class: {item.class_name}
Complexity: {item.complexity_notes[:200]}
"""

        # summary_llm = self.llm.with_structured_output(ProjectAnalysis)

        prompt = f"""
    You are a senior Java Spring Boot architect.

    Create a concise high-level architecture summary for this project.

    Rules:
    - Maximum 300 words total.
    - Do not include file-by-file details.
    - Do not include method-level details.
    - Focus only on project purpose, architecture, technology stack, and complexity.
    - Return valid structured JSON only.

    Project name:
    {project_name}

    File summaries:
    {summary_text}
    """

        summary_llm = self.llm.with_structured_output(ProjectSummary)
        input_tokens = count_tokens(prompt)
        result = summary_llm.invoke(prompt)

        # result.files = file_analyses

        output_text = result.model_dump_json()
        output_tokens = count_tokens(output_text)

        project_analysis = ProjectAnalysis(
        project_name=result.project_name,
        high_level_overview=result.high_level_overview,
        architecture_summary=result.architecture_summary,
        files=file_analyses
    )

        return {"analysis": project_analysis,
                "input_tokens": input_tokens,
                "output_tokens":output_tokens
        }


def save_json(project_analysis, output_file):
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(project_analysis.model_dump(), f, indent=2)
