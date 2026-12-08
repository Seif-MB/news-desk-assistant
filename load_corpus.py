from datasets import load_dataset

# Loading the AG News dataset
ds = load_dataset("fancyzhx/ag_news", split="train")


ds = ds.shuffle(seed=42).select(range(10000))


documents = list(ds["text"])


num_documents = len(documents)
num_tokens = sum(len(doc.split()) for doc in documents)
average_length = num_tokens / num_documents


print(f"Loaded {num_documents} documents")

print(
    f"{num_documents} documents, "
    f"{num_tokens} tokens, "
    f"{average_length:.0f} tokens/doc on average"
)
