# Human Evaluation Data

This directory provides human evaluation data and corresponding automated evaluation scores for the paper *Integrated Evaluation Framework for Retrieval-Augmented Generation* (RAGIEN). The human evaluation covers 50 randomly selected RAG outputs from 43 source papers, independently assessed by five annotators.

## Dataset

[`human_evaluation_50_all_metrics.csv`](human_evaluation_50_all_metrics.csv) contains anonymized individual annotations, majority-vote labels, automated evaluation scores, binary decisions, and agreement indicators.

## Data Fields

| Column | Description |
| --- | --- |
| `item_id` | Human evaluation item identifier (H001–H050). |
| `case_id` | Benchmark item identifier. |
| `paper_id`, `question_idx` | Source paper identifier and question index. |
| `annotator_01`–`annotator_05` | Individual annotations (1: correct, 0: incorrect). |
| `positive_votes` | Number of annotators who classified the answer as correct. |
| `human_majority` | Majority-vote label (1 for at least three positive votes, 0 otherwise). |
| `rep_score`, `sbert_score`, `rs_score` | REP Score, SBERT Score, and their harmonic mean (RS Score). |
| `ragas_factual_correctness`, `ragas_semantic_similarity` | RAGAS Factual Correctness and Semantic Similarity scores. |
| `ragas_answer_correctness` | Harmonic mean of the two RAGAS component scores, as defined in the paper. |
| `gpt_o3_correctness`, `gpt_5_4_correctness` | GPT-o3 and GPT-5.4 Answer Correctness scores. |
| `bleurt_20` | BLEURT-20 score. |
| `*_label` | Binary evaluation label (1 for scores ≥ 0.5, 0 otherwise). |
| `*_agrees_human` | Agreement with the majority-vote human label (1: agreement, 0: disagreement). |

## Evaluation Procedure

Annotators independently assessed whether each generated answer was factually consistent with the source material and adequately addressed the question without substantive errors or omissions. Annotators were blinded to the automated evaluation results and each other's judgments. Final human labels were determined by majority voting.

The agreement rates and Cohen's kappa values were calculated by comparing each automated evaluator's binary labels with the majority-vote human labels using a threshold of 0.5.

## Results

| Evaluator | Agreeing Items | Agreement (%) | Cohen's κ |
| --- | ---: | ---: | ---: |
| RS Score | 48/50 | 96.0 | 0.8516 |
| RAGAS | 42/50 | 84.0 | 0.5699 |
| GPT-o3 | 45/50 | 90.0 | 0.7216 |
| GPT-5.4 | 46/50 | 92.0 | 0.7691 |
| BLEURT-20 | 41/50 | 82.0 | 0.5614 |

The human evaluation yielded 41 positive and 9 negative majority-vote labels. Unanimous agreement was observed on 46 of 50 items (92.0%), with a mean pairwise agreement of 96.8% and Fleiss' kappa of 0.8952.

## Source Dataset

[arXiv Scientific Research Papers Dataset](https://www.kaggle.com/datasets/sumitm004/arxiv-scientific-research-papers-dataset)

