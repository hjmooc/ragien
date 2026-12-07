# RAGIEN

<p align="center">
  <img src="RAGIEN_logo.png" alt="RAGIEN logo" width="520">
</p>

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21769502-1682D4.svg?logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.21769502)

RAGIEN contains the core source code associated with the manuscript **“Integrated Evaluation Framework for Retrieval-Augmented Generation.”** The repository includes a QA-pair generation workflow and an evaluation workflow for RAG answers.

## Associated manuscript

- **Title:** Integrated Evaluation Framework for Retrieval-Augmented Generation
- **Authors:** Jung-Muk Hwang and Seung-Hyun Moon
- **Affiliation:** Department of Computer Science, Kwangwoon University, Seoul 01897, Republic of Korea

## Repository structure

```text
.
├── qa_generation.py                 # Original single-file QA generation code
├── evaluation.py                    # Original single-file evaluation code
├── qa_generation/
│   └── src/
│       ├── chain/                    # Prompt, formatting, and grading chains
│       ├── paper_train_data.json     # Sample paper records
│       ├── qa_generation.py          # Modular QA generation workflow
│       └── qa_gen_test.ipynb         # QA generation example
├── evaluation/
│   └── src/
│       ├── metrics/                  # Evaluation metrics
│       ├── models/                   # Model loaders
│       ├── utils/                    # Shared preprocessing functions
│       ├── evaluation.py             # Modular evaluation workflow
│       ├── main.py                   # Command-line entry point
│       └── eval_test.ipynb           # Evaluation example
├── CITATION.cff
├── LICENSE
└── requirements.txt
```

The modular code under `qa_generation/src` and `evaluation/src` is the recommended entry point. The two Python files in the repository root are retained as the original single-file implementations.

## Environment

The included QA generation notebook was created with Python 3.12.3. QA generation also requires a running [Ollama](https://ollama.com/) server. Evaluation downloads the following pretrained resources on first use:

- `intfloat/multilingual-e5-large-instruct`
- `all-mpnet-base-v2`
- `word2vec-google-news-300`

## Installation

```bash
git clone https://github.com/hjmooc/ragien.git
cd ragien

python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Download the NLTK resources used for tokenization and part-of-speech tagging:

```bash
python -m nltk.downloader punkt punkt_tab stopwords averaged_perceptron_tagger averaged_perceptron_tagger_eng
```

## QA-pair generation

The modular QA generation code uses these Ollama models:

```bash
ollama pull deepseek-r1:14b
ollama pull gemma3:12b
```

Start Ollama before running the code:

```bash
ollama serve
```

The input file must be a JSON object or a list of JSON objects. The included `qa_generation/src/paper_train_data.json` uses this structure:

```json
{
  "id": "abs-2305.14331v2",
  "title": "Paper title",
  "first_author": "First author",
  "summary": "Paper abstract or source passage"
}
```

Run the example notebook from its directory:

```bash
cd qa_generation/src
jupyter lab qa_gen_test.ipynb
```

The notebook writes accepted QA pairs to `qa_generation/src/result/`. The output prefix, number of QA pairs, requirements, example, and acceptance threshold can be changed in the notebook.

## RAG answer evaluation

The evaluation input is a JSON object keyed by item identifier. Each item must contain equally sized `question`, `ground_truth`, and `answer` lists:

```json
{
  "paperabs-2305.14331v2": {
    "question": ["Question text"],
    "ground_truth": ["Reference answer"],
    "answer": ["Generated answer"]
  }
}
```

By default, the evaluation code removes the first five characters from each top-level key before matching it to the `id` field in the source-data file. Set `--id-prefix-length 0` when the keys already match the source IDs.

Run the modular evaluator as follows:

```bash
cd evaluation/src
python main.py \
  --input /path/to/evaluation_input.json \
  --source-data ../../qa_generation/src/paper_train_data.json \
  --csv-output result/eval_result.csv \
  --json-output result/eval_result.json
```

The evaluator reports BLEU, ROUGE-L, WMD, BERT embedding similarity, SBERT similarity, REP Score, and RS Score. RS Score is the harmonic mean of SBERT similarity and REP Score in this implementation.

The same workflow is also available in `evaluation/src/eval_test.ipynb`.


## Evaluation Data and Reproducibility

The evaluation data and reproducibility materials for the
December 2026 manuscript revision are available in
[`data`](data/).

- `benchmark_evaluation_250.csv`: 250-QA benchmark and
  stored evaluation scores.
- `human_evaluation_50_all_metrics.csv`: anonymized
  individual annotations from five annotators, majority-vote
  labels, and automated evaluation scores for 50 RAG outputs.
- `verify_results.py`: reproduction of the reported
  agreement statistics from the stored evaluation results.

To verify the results:

```bash
python data/revision_261207/verify_results.py
```

### Archived Releases

The RAGIEN project is archived on Zenodo:

https://doi.org/10.5281/zenodo.21769501


## Citation

Citation metadata is provided in `CITATION.cff`. 

## License

The source code is released under the MIT License. Pretrained model weights remain subject to their original licenses. The bibliographic metadata and abstracts in the sample JSON file remain subject to the terms of their original sources.
