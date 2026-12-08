# News Desk Assistant

## Project Description

This project aims to develop an NLP-based application for analysing and retrieving English news texts.

## Corpus

- Dataset: AG News
- Source: https://huggingface.co/datasets/fancyzhx/ag_news
- Language: English
- Number of documents: 10,000 (selected subset)
- Categories: World, Sports, Business, Science and Technology

## Project Objectives

- Search news articles using TF-IDF.
- Classify news articles by topic.
- Extract named entities.
- Generate summaries.
- Perform semantic search using embeddings.
- Implement Retrieval-Augmented Generation (RAG).

## Installation

Create a virtual environment and install the dependencies from requirements.txt.

## Week 1 Progress

Set up: 
During the first week, I set up my GitHub repository, created a Python virtual environment and installed libraries

Then I selected 10,000 English news articles from the AG News dataset for my News Desk Assistant project.

I chose this corpus because it offers a variety of news articles grouped into four thematic categories  which makes it relevant to our task and allows us to test and evaluate our model effectively.

I implemented a baseline search engine using TF-IDF and cosine similarity, tested the local LLM Qwen2.5:1.5b (Ollama) and Python  and recorded a Time Capsule experiment.

Difficulty: 

I implemented a baseline search engine using TF-IDF and cosine similarity, tested the local LLM Qwen2.5:1.5b through Ollama and Python, and recorded a Time Capsule experiment.

One difficulty I encountered was finding the right query formulation to obtain relevant results and high similarity scores particularly when using synonyms such as petroleum costs instead of oil prices.
