from components.summary_viewer import generate_summary

sample_text = (
    "Natural language processing (NLP) enables computers to understand human language. "
    "Extractive summarization selects the most important sentences from a text to form a concise summary. "
    "This project uses an NLP-only approach without transformers or external APIs, relying on tokenization and frequency-based scoring. "
    "The summarizer ranks sentences and returns the top ones in their original order. "
    "It is fast and suitable for local execution on small-to-medium documents. "
    "Developers can extend it with TextRank or graph-based algorithms if needed."
)

print('--- SAMPLE TEXT ---')
print(sample_text)
print('\n--- GENERATED SUMMARY ---')
print(generate_summary(sample_text, length=2))
