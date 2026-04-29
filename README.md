
# How to run this project?

- run this on terminal:

    pip install -r requirements.txt (it is recommended to use virtual env)

- then run:

    python3 app.py (chooses models smartly) [recommended]
OR
    python3 app.py --model large (if you wnat to force use only mistral large)
OR
    python3 app.py --model small (if you wnat to force use only mistral small)

- Addtional cli parameters:

    python3 app.py --diff {diff path} (incase u need to spcify a path for the diff file to run on, else by default it searches project root diretory for diff file)

    python3 app.py --label yes/no 

- Note: you can set/tune several global parameters in config.py to tune project's performance

- To get a summary of classification in each file run:

    python3 project_analysis_test.py 



# Key structure and folders

- add diff file (.diff) 
- detailed llm logs under /diff_logs
- final labels under /code_labels, diff_labels has a label for each file, diff_ai_label has a single label for the entire diff file


# AI vs Human Code Detector

A Python tool to analyze code changes in `.diff` files and classify whether code snippets are **AI-generated, human-written, or AI-assisted**, using a combination of heuristic rules and the Mistral LLM API.  

 