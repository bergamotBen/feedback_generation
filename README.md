# Generating formative feedback with DSPy

A sample of some of the techniques used during my MSc project using small language models to generate formative writing feedback.

❗️ This repo is under active development! Check back tomorrow! ❗️

## Contents

- 💡 [Abstract](#-abstract)
- ⚙️ [Tools used](#️-tools)
- 📝 [Data and preprocesssing](#-data-and-preprocessing)
- 💬 [Feedback in the dataset](#-feedback-in-the-dataset)
- 🤖 [Models](#-models)
- 🗺️ [Method](#️-method)
- 🧠 [The vector database](#-the-vector-database)
- 🦉 [Judges and quality metrics](#-judges-and-quality-metrics)

## 💡 Abstract

Generative AI is reshaping the educational landscape, offering a range of tools designed to enhance teachers’ productivity and enhance student outcomes. My research explores the application of small language models to address a challenge teachers face on a daily basis: providing effective and personalised formative feedback. By focusing on the writing of students retaking GCSE English, I aim to produce feedback which relates to the structure, purpose and audience of written communication. I explore the viability of different prompt engineering techniques with Declarative Self-improving Python (DSPy) and small language models to support both students and teachers, using a novel dataset of students’ writing annotated with teacher-written feedback. I evaluate the quality, characteristics and limitations of generated feedback. I find that generated feedback can achieve ratings comparable with human feedback, prompt technique may have a greater impact on perceived quality than model size and that managing example selection with DSPy optimisers increases the perceived overall quality of few-shot prompts.

## ⚙️ Tools

- Ollama: an open-source tool for running LLMs locally.
- DSPy: a framework that automates prompt optimisation and orchestrates LLMs.
- Langchain: a framework for developing LLM applications.
- Chroma: an open-source vector database.
- Pandas: a Python library for manipulation and analysis of structured data.

The full list of packages is listed in `requirements.txt`.

## 📝 Data and preprocessing

The dataset created for the dissertation contains materials licensed for educational purposes only. The data used in this repo is adapted from the [Persuade 2.0 Corpus](https://www.kaggle.com/datasets/nbroad/persaude-corpus-2) To emulate the examples of writing used in my dissertation (GCSE English students), I have selected a random sample of 100 essays by tenth grade students. From this set, I selected 100 paragraphs longer than six words.

The columns 'ID', 'text' and 'score' in [data.csv](data.csv) come from the original corpus.

### 💬 Feedback in the dataset

For demonstration purposes, the `feedback` column in [data.csv](data.csv) is generated using the model developed during the project.

## 🤖 Models

- [Llama3.2:3b](https://ollama.com/library/llama3.2) for speedy inferences.
- [Mistral:7b](https://ollama.com/library/mistral) for judging and more detailed inferences.

## 🔁 Optimising the prompt

Using a DSPy Module (WriteFeedback), the LabeledFewShot optimizer (/teleprompter) and Evaluate, I created an optimised few-shot prompt.

### 🧠 The vector database

The dataset is vectorised into documents with the following structure:

```python
    feedback_doc = Document(
        page_content=data['feedback'],
        metadata= {'areas_for_development': areas_for_development,
                   'essay_ID': data['essay_ID'],
                   'paragraph_number': data['paragraph_number'],
                   'improvement': data['improvement'],
                   'theme': data['theme'],
                   'reasoning': data['reasoning'],
                   'text': data['text']
                   }
    )
```

### 🦉 Judges and quality metrics
