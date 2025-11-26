from transformers import pipeline

# Load model once
summarizer = pipeline(
    "summarization",
    model="t5-small"
)

def summarize_text(text: str) -> str:
    if len(text) > 2000:
        text = text[:2000]

    result = summarizer(text, max_length=250, min_length=80, do_sample=False)
    return result[0]["summary_text"]
