import argparse
import json
from pathlib import Path

from evaluation import evaluate


def parse_args():
    base_dir = Path(__file__).resolve().parent
    repo_dir = base_dir.parents[1]

    parser = argparse.ArgumentParser(description="Evaluate RAG answers with the RAGIEN metrics.")
    parser.add_argument("--input", required=True, help="JSON file containing questions, references, and answers.")
    parser.add_argument(
        "--source-data",
        default=str(repo_dir / "qa_generation" / "src" / "paper_train_data.json"),
        help="JSON file containing the source records.",
    )
    parser.add_argument(
        "--csv-output",
        default=str(base_dir / "result" / "eval_result.csv"),
        help="Path for the CSV output.",
    )
    parser.add_argument(
        "--json-output",
        default=str(base_dir / "result" / "eval_result.json"),
        help="Path for the JSON output.",
    )
    parser.add_argument(
        "--id-prefix-length",
        type=int,
        default=5,
        help="Number of leading characters removed from each input key before source lookup.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    input_path = Path(args.input).expanduser().resolve()
    source_path = Path(args.source_data).expanduser().resolve()
    csv_output = Path(args.csv_output).expanduser().resolve()
    json_output = Path(args.json_output).expanduser().resolve()

    csv_output.parent.mkdir(parents=True, exist_ok=True)
    json_output.parent.mkdir(parents=True, exist_ok=True)

    with input_path.open("r", encoding="utf-8") as file:
        data_json = json.load(file)

    evaluate(
        data_json=data_json,
        csv_output=csv_output,
        json_output=json_output,
        src_file=source_path,
        id_prefix_length=args.id_prefix_length,
    )


if __name__ == "__main__":
    main()
