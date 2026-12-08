 Experiment 1 – Successful Query

Query: "oil prices"

Objective: Retrieve articles discussing oil prices.

Results:

(score 0.540) High oil prices results in lower stock prices

(score 0.503) Oil prices stronger in London trading after supply worries

(score 0.493) Oil prices fall to $51.97

(score 0.493) Stox #39; surge fueled by dip in oil prices

(score 0.492) Italian Consumer Prices Rose in August as Oil Prices surged

2.4. Experiment 2 – Synonym-Based Query

Query: "petroleum costs"

Objective: Evaluate whether TF-IDF can retrieve similar documents when synonyms are used instead of the original query terms.

Results:

(score 0.323) OPEC asks US to use oil reserves

(score 0.269) Import Prices Rise Less Than Expected

(score 0.261) Consumer Prices Fall As Gas Costs Drop

(score 0.244) High oil costs hit more airlines

(score 0.229) Fuel Costs Blight BA Profits


Step 5 – Local LLM and Time Capsule


Objective:


The objective of this step is to install and test a local large language model and evaluate its ability to answer a corpus-specific question without access to the documents.


Explain TF-IDF in two sentences.

Model response:

TF-IDF is a technique used in information retrieval and text mining to measure the importance of a word in a document relative to the whole corpus. It is based on two factors: Term Frequency (how often a word appears in a document) and Inverse Document Frequency (how rare a word is across all documents). By combining these two factors, TF-IDF provides a weighted score for each term, highlighting the words that are both common and unique, thus helping to identify important content in a document.


Time Capsule – LLM Without Corpus Access

Objective:

Evaluate whether the local LLM can answer a specific question about the AG News corpus without access to its documents.

Question:

According to my AG News corpus, who is the author of the article titled "Stox #39; surge fueled by dip in oil prices"?

Model response:

I'm sorry, but I don't have access to the AG News corpus or any specific documents within it. To provide you with the name of the author, I would need the actual text of the article or a citation of the document. If you could provide a specific article or a sample of the text, I could offer some general advice on how to identify the author.
