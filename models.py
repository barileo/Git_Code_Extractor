from typing import List, Optional

from pydantic import BaseModel


class MethodInfo(BaseModel):
    name: str
    signature: str
    description: str
    complexity: Optional[str] = None


class FileAnalysis(BaseModel):
    file_path: str = ""
    class_name: Optional[str] = None
    purpose: str
    key_methods: List[MethodInfo]
    dependencies: List[str]
    complexity_notes: str
    noteworthy_aspects: List[str]

class ProjectSummary(BaseModel):
    project_name: str
    high_level_overview: str
    architecture_summary: str

class ProjectAnalysis(BaseModel):
    project_name: str
    high_level_overview: str
    architecture_summary: str
    files: List[FileAnalysis]