Codebase Analyzer by Barinder Singh
Overview
This project is an LLM-powered codebase analysis tool that clones a GitHub repository (https://github.com/codejsha/spring-rest-sakila), reads source files, analyzes the code using a Large Language Model, and produces a structured JSON knowledge representation of the project.

Objective
The goal of this project is to automatically analyze a source code repository and generate machine-readable structured insights such as:
* High-level project overview
* Architecture summary
* File purpose
* Class information
* Method signatures
* Method descriptions
* Dependencies
* Complexity notes
* Noteworthy observations
Output is generated in JSON format and can be used for documentation, onboarding, or knowledge indexing.

Repository Analyzed
GitHub Repository:
https://github.com/codejsha/spring-rest-sakila
This repository is a Java + Spring Boot REST API application built around the Sakila sample database.

Solution Architecture
The application follows the workflow below:
Clone Git Repository1 Load Source Files2 Filter Relevant Files
3 Chunk Large Files4 Send Chunks to LLM5 Extract Structured Knowledge6 Merge File-Level Analysis7 Generate Project Summary8 Export JSON Output


Key Components
main.py
Entry point of the application. It has 7 steps to process the GIT location
Responsible for:
* loading environment variables
* cloning repository
* reading files
* chunking content
* calling the LLM analyzer
* generating final JSON output
* calculating token usage and estimated API cost

gitLoader.py
Handles repository ingestion.
Responsibilities:
* clone GitHub repository locally
* recursively scan source files
* ignore build/system folders
* filter files by extension
* split large files into manageable chunks
Supported file types:
* .java
* .xml
* .properties
* .yml
* .yaml
* .md
Ignored folders:
* .git
* target
* build
* .idea
* .vscode

llm_analyzer.py
Responsible for LLM orchestration.
Main tasks:
* analyze code chunks individually
* extract structured file-level insights
* merge chunk-level analysis
* generate overall project summary
The LLM is configured using structured output with Pydantic models to ensure JSON consistency.

models.py
Contains Pydantic schema definitions for:
* MethodInfo
* FileAnalysis
* ProjectSummary
* ProjectAnalysis
These models ensure predictable machine-readable JSON output.

token_counter.py
Tracks:
* prompt token count
* response token count
* total token usage
* estimated API cost
This helps measure scalability and operational cost. The cost has been assumed and doesn’t provide an accurate picture of cost.

config.py
Loads configurable settings from environment variables.
Used for:
* valid file extensions
* ignored directories
This makes the analyzer reusable across different repositories without code changes. Especially loading the files supported and the folders to be ignored.

LLM Used
This implementation currently uses:
Claude Haiku via LangChain
OpenAI via LangChain

LangSmith 
* LangSmith observability dashboards

Token Management Strategy
Large repositories can exceed LLM context limits.
To prevent this:
* files are split into chunks of 4000 characters
* overlap of 300 characters is maintained between chunks
* each chunk is analyzed independently
* results are merged later
This ensures efficient processing while staying within model token limits.

Cost Estimation
The project calculates:
* total input tokens
* total output tokens
* estimated LLM API cost
This provides visibility into cost per repository analysis and helps estimate production-scale usage. Again, the cost is the estimation, we can update the variables in the token_counter.py file to get more accurate cost estimation.

How to Run
1. Install dependencies
* Have used uv package manager
* Install the libraries
uv venv
uv sync

2. Configure environment variables
Create .env
Example:
Update these variables
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
GIT_URL=https://github.com/codejsha/spring-rest-sakila.git
GIT_FOLDER=spring-rest-sakila
VALID_EXTENSIONS=.java,.xml,.properties,.yml,.yaml,.md
IGNORE_FOLDERS=.git,target,build,.idea,.vscode
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=
LANGSMITH_PROJECT=codebase-analyzer

3. Run
Python main.py
Output
Output file generated:
output/codeExtract.json
The JSON contains:
* project metadata
* architecture summary
* file-level analysis
* class summaries
* extracted methods
* dependencies
* complexity notes

Design Considerations / Best Practices
This implementation was designed with the following considerations:
* token-aware LLM chunking
* structured JSON output via Pydantic
* configurable environment-driven setup
* modular code organization
* retry-safe processing for large repositories
* API cost visibility
* extensibility for future repositories

Assumptions
* repository source files are UTF-8 readable
* only configured file extensions are analyzed
* generated LLM summaries are approximate and intended for documentation/knowledge extraction purposes

Limitations
* complexity analysis is LLM-inferred, not compiler-derived
* very large repositories may require batching or async processing
* output quality depends on model capability
* generated summaries may occasionally require manual review

Future Improvements
Potential future enhancements:
* parallel chunk processing
* vector storage for semantic search
* repository Q&A over extracted knowledge
* embedding-based code search
* support for additional programming languages
* incremental re-analysis of changed files only

Author
Developed by Barinder Singh
LLM-powered code analysis prototype for automated source code understanding and structured knowledge extraction.
