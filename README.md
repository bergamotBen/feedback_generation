# Generating formative feedback with DSPy

A sample of some of the techniques used during my MSc project using small language models to generate formative writing feedback.

## Contents

- ⚙️ [Tools](#️-tools)
- ▶️ [Try it for yourself](#️-try-it-for-yourself)
- 📝 [Data and preprocesssing](#-data-and-preprocessing)
- 💬 [Feedback in the dataset](#-feedback-in-the-dataset)
- 🤖 [Models](#-models)
- 🔁 [Optimising the prompt](#-optimising-the-prompt)
- 🧠 [The vector database](#-the-vector-database)
- 🦉 [Evaluator](#-evaluator)

## ⚙️ Tools

- Ollama: an open-source tool for running LLMs locally.
- DSPy: a framework that automates prompt optimisation and orchestrates LLMs.
- Langchain: a framework for developing LLM applications.
- Chroma: an open-source vector database.
- Pandas: a Python library for manipulation and analysis of structured data.
- Streamlit: a little app builder.

The full list of packages is listed in `requirements.txt`.

## ▶️ Try it for yourself

Have a look at the results on your local machine.

1. Create a venv

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install requirements

```bash
pip install -r requirements.txt
```

3. Run the app

```bash
cd app
streamlit run app.py
```

## 📝 Data and preprocessing

The dataset created for the dissertation contains materials licensed for educational purposes only. The data used in this repo is adapted from the [Persuade 2.0 Corpus](https://www.kaggle.com/datasets/nbroad/persaude-corpus-2) To emulate the examples of writing used in my dissertation (GCSE English students), I have selected a random sample of 100 essays by tenth grade students. From this set, I selected 100 paragraphs longer than six words.

The columns 'ID', 'text' and 'score' in [data.csv](data/data.csv) come from the original corpus.

### 💬 Feedback in the dataset

For demonstration purposes, the `feedback` columns in [data.csv](data/data.csv) are generated using the model developed during the project.

## 🤖 Models

- [Llama3.2:3b](https://ollama.com/library/llama3.2) for speedy inferences.
- [Mistral:7b](https://ollama.com/library/mistral) for judging and more detailed inferences.

## 🔁 Optimising the prompt

[This notebook](prompt_optimiser.ipynb) uses a DSPy Module (WriteFeedback), the LabeledFewShot optimizer (/teleprompter) and Evaluate, to create an optimised [few-shot prompt](data/optimized_write_feedback.json).

### 🧠 The vector database

The training dataset is vectorised into documents with the following structure:

```python
    feedback_doc = Document(
        page_content=data['feedback'],
        metadata= {'text': data['text']}
    )
```

The documents are used as a knowledge base when the Evaluator is at work.

### 🦉 Evaluator

The evaluator uses a test set of unseen examples and a quality metric. An optimum prompt is chosen through iterating over combinations of examples from the training data and scoring their quality. The results for this optimization:

```raw
Average Metric: 62.00 / 20 (310.0%):
100%|██████████| 20/20
[05:46<00:00, 17.33s/it]
2025/10/08 11:47:13
INFO dspy.evaluate.evaluate: Average Metric: 62 / 20 (310.0%)
```

(I struggle to make sense of this, if anyone can explain it to me, it'd be a great help!) Broadly, it says that out of the 20 iterations, the average score by the judge was 3.1 / 5. Not particularly great, but I think this can be attributed to the artificial data.
