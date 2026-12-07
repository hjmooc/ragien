# RAGIEN Evaluation Data

This directory contains the benchmark data and human evaluation results for the paper *Integrated Evaluation Framework for Retrieval-Augmented Generation*.

## Files

| File | Description |
| --- | --- |
| `benchmark_evaluation_250.csv` | 250 QA records from 84 arXiv papers, including questions, reference answers, generated RAG answers, and evaluation scores. |
| `human_evaluation_50_all_metrics.csv` | 50 randomly selected RAG outputs from 43 source papers, including individual annotations from five human annotators, majority-vote labels, and automated evaluation scores. |

## Data Description

### Identifiers

- `case_id`: Item identifier in the 250-QA benchmark.
- `paper_id`: Source paper identifier.
- `question_idx`: Question index within each source paper.
- `item_id`: Item identifier in the human evaluation subset (H001–H050).

### Evaluation Metrics

- **RAGIEN:** REP Score, SBERT Score, and RS Score.
- **RAGAS:** Factual Correctness, Semantic Similarity, and their harmonic mean (RAGAS-based Answer Correctness).
- **GPT-based evaluators:** GPT-o3 and GPT-5.4.
- **Non-LLM baselines:** Exact Match, BLEU-4, ROUGE, BERTScore, and BLEURT-20.

RS Score and RAGAS-based Answer Correctness are calculated using the harmonic mean of their respective component scores. Negative SBERT cosine similarities are mapped to zero, with the original values recorded in `sbert_raw_cosine`.

The `ragas_model_output` column records the answer text evaluated by RAGAS, and `ragas_answer_text_differs` indicates formatting differences from the corresponding RAG answer.

### Human Annotations

- `annotator_01`–`annotator_05`: Anonymized individual annotations (1 = correct, 0 = incorrect).
- `positive_votes`: Number of annotators who classified the answer as correct.
- `human_majority`: Final label determined by majority voting.
- `*_label`: Binary evaluation label obtained using a threshold of 0.5.
- `*_agrees_human`: Agreement between the automated evaluation label and the human majority label.

Answers were classified as correct if they were factually consistent with the source material and adequately addressed the question without substantive errors or omissions.

## Data Source

The benchmark was constructed using the [arXiv Scientific Research Papers Dataset](https://www.kaggle.com/datasets/sumitm004/arxiv-scientific-research-papers-dataset).

For further details on the evaluation methodology and experimental results, refer to the paper.
