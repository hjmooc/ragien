from pathlib import Path

import pandas as pd

from metrics.bleu import bleu_n
from metrics.embedding import get_bert_score, get_sbert_score
from metrics.hallucination import compute_rep_score
from metrics.rouge import rouge_l
from metrics.wmd import wmd_score
from utils.preprocessing import filter_artwork_by_id


def evaluate(data_json, csv_output, json_output, src_file, id_prefix_length=5):
    results = []

    for item_id, content in data_json.items():
        questions = content["question"]
        ground_truths = content["ground_truth"]
        answers = content["answer"]
        source_id = item_id[id_prefix_length:] if id_prefix_length else item_id
        source = filter_artwork_by_id(source_id, src_file)

        for idx, (question, ground_truth, answer) in enumerate(
            zip(questions, ground_truths, answers)
        ):
            sentences = [ground_truth, answer]

            bleu = bleu_n(ground_truth, answer)
            rouge = rouge_l(ground_truth, answer)
            wmd = wmd_score(ground_truth, answer)
            bert = get_bert_score(sentences)
            sbert = get_sbert_score(sentences)
            rep_score = compute_rep_score(ground_truth, answer, source)

            if sbert > 0 and rep_score > 0:
                rs_score = 2.0 / ((1.0 / sbert) + (1.0 / rep_score))
            else:
                rs_score = 0.0

            results.append(
                [
                    item_id,
                    idx + 1,
                    question,
                    answer,
                    ground_truth,
                    bleu,
                    rouge,
                    wmd,
                    bert,
                    sbert,
                    rep_score,
                    rs_score,
                ]
            )

            print(
                f"{item_id} - {idx + 1}/{len(questions)} "
                f"SBERT: {sbert:.4f}, REP: {rep_score:.4f}, RS: {rs_score:.4f}"
            )

    df_results = pd.DataFrame(
        results,
        columns=[
            "paper_id",
            "Question_Number",
            "Question",
            "Answer",
            "Ground Truth",
            "BLEU",
            "ROUGE-L",
            "WMD",
            "BERT",
            "SBERT",
            "REP",
            "RS",
        ],
    )

    csv_path = Path(csv_output)
    json_path = Path(json_output)
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.parent.mkdir(parents=True, exist_ok=True)

    df_results.to_csv(csv_path, index=False, encoding="utf-8")
    print(f"Evaluation completed. CSV saved to '{csv_path}'.")

    df_results.to_json(json_path, orient="records", force_ascii=False, indent=4)
    print(f"Evaluation completed. JSON saved to '{json_path}'.")
