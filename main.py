import os
import time
from dotenv import load_dotenv

load_dotenv()

from gitLoader import chunk_file, clone_git, load_git_files
from llm_analyzer import CodebaseAnalyzer, save_json
from token_counter import estimate_cost



def main():
    print("Hello from codeextracter!")

    if not os.getenv("OPENAI_API_KEY"):
        raise Exception("OpenAIKey not configured in env")
    
    if not os.getenv("GIT_URL"):
        raise Exception("GIT URL is missing")
    
    if not os.getenv("GIT_FOLDER"):
        raise Exception("GIT Folder is missing")

    os.makedirs("output", exist_ok=True)

    print("1: Cloning to GIT repository")
    git_folder = clone_git()

    print("2: Reading git files")
    files = load_git_files(git_folder)

    print(f"Total files loaded form GIT: {len(files)}")

    print("3: Chunking the content of all the code files from GIT")
    all_chunks = []
    for file in files:
        chunks = chunk_file(file["file_path"], file["content"])
        all_chunks.extend(chunks)

    print(f"Total chunks created from repor {len(all_chunks)}")

    print("4: Running LLM to analyze code")
    analyzer = CodebaseAnalyzer()
    analyses = []

    total_input_tokens = 0
    total_output_tokens = 0

    for index, chunk in enumerate(all_chunks):
        try:
            print(f"Analysing chunk {index +1} / {len(all_chunks)}")
            result = analyzer.analyze_chunk(chunk)

            analyses.append(
                result["analysis"]
            )

            total_input_tokens += result["input_tokens"]
            total_output_tokens += result["output_tokens"]
            
            
            # To avoid API throttleing issue
            # Not needed if using my local Ollama model
            time.sleep(0.5)

            # if index > 1:
            #     break

        except Exception as ex:
            print(
                f"Error in LLM while analyzing th chunk {index+1}. With exception {ex}"
            )

    print(f"Total analyses {len(analyses)}")

    print("5: Merge all the results that have been analysed")
    merged_results = analyzer.merge_file_results(analyses)

    print("6: Create overall project summary")
    project_summary = analyzer.create_project_summary(merged_results)
    total_input_tokens +=project_summary["input_tokens"]
    total_output_tokens +=project_summary["output_tokens"]

    print("STEP 7: Writing JSON output")
    save_json(project_summary["analysis"], "output/codeExtract.json")

    cost_summary = estimate_cost(
        total_input_tokens,
        total_output_tokens
    )
    
    print(f"Total input tokens: {total_input_tokens}")
    print(f"Total output tokens: {total_output_tokens}")
    print(f"Total cost ${cost_summary['total_cost_usd']}")


    print("Complete")


if __name__ == "__main__":
    main()
