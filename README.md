# SurveyOpsPlus (SurveyOps+) Keystone POC

A proof of concept that uses **Google Gemini** (via `google-genai`) to analyze cargo/container images against **compliance documentation** (PDF context). The system extracts structured observation tags, location descriptions, and supporting references to assist shipping container damage surveys and report drafting.

---

<div align="center">

  [![Language](https://img.shields.io/badge/Language-Python-green)](#)

</div>

## Features

- **Document + image analysis** — Upload a PDF compliance manual and a cargo image, Gemini returns structured findings.
- **Attention flags** — Concerning items are marked with (NEEDS ATTENTION) in the output.
- **Multi-image workflows** — Extract tags across many images and optionally generate a draft report from a template + sample reports.
- **Grounded web lookup** — Some prompts enable Google Search grounding via the Gemini tools configuration.

---

## Research

- **Compliance Documentation Collection (Harshaun Khehra)**  
  To test the LLM across multiple inspection scenarios, compliance documentation was collected for different cargo categories such as refrigerated cargo, rice storage, and other shipping goods. These documents provide domain-specific context that the LLM can reference when analyzing inspection images.

- **Inspection Image Dataset Preparation (Harshaun Khehra)**  
  Images corresponding to the collected compliance documentation were gathered to simulate real inspection scenarios. These images are used as inputs for the experiments to validate whether the LLM can generate meaningful observations based on both the visual data and reference manuals.

- **Prompt Engineering for Structured Metadata Extraction (Shrey Deshmukh)**  
  Experiments were conducted to determine how prompt structure affects the consistency of metadata extraction from inspection images. Initial prompts often produced inconsistent formatting or missing fields. Prompts were refined to request structured JSON outputs containing tags, location descriptions, and supporting references so that the output could be reliably used in later stages of the pipeline.

- **Grounding Observations Using Documentation References (Shrey Deshmukh)**  
  Prompts were designed to encourage the model to reference supporting documentation when generating inspection observations. The output format includes fields such as `manual_ref`, `manual_ref_description`, and `internet_ref_links`, allowing the model to cite relevant sections of compliance manuals or external references that support its findings.

- **Evaluation Pipeline Investigation (Team)**  
  To measure the accuracy of generated reports, an evaluation pipeline was explored using a secondary "judge LLM". This evaluation compares generated reports against reference reports using a rubric to determine how closely the generated output matches expected inspection findings.
  
---

## Prerequisites

- **Python** 3.10+
- **pip**
- **Google AI API key** with access to Gemini (e.g. [Google AI Studio](https://aistudio.google.com/))

---

## Installation

Create a virtual environment and install dependencies (note: the file is currently named `requirments.txt`):

```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirments.txt
```

To deactivate the virtual environment:

```bash
deactivate
```
---

## Environment Setup

Provide your Gemini API key via either:

- Exporting an environment variable, or
- Creating a local `.env` file (the repo ignores `.env` via `.gitignore`)

Export in your shell:

```bash
export GOOGLE_API_KEY="your_gemini_api_key_here"
```

Or create `.env`:

```bash
GOOGLE_API_KEY=your_gemini_api_key_here
```
---

## Usage

The entrypoint is `python -m src.main`. It runs an experiment selected by `-e/--experiment`.

```bash
# Experiment 0: single image + manual → JSON tags
python -m src.main -e 0

# Experiment 1: multi-image tag extraction + report generation
python -m src.main -e 1
```

Selecting provider/model (defaults: `--provider google`, `--model gemini-2.5-flash`):

```bash
python -m src.main -e 1 -p google -m gemini-2.5-flash
```

To run Evaluation script:
```bash
python3 -m src.test_eval
```
### Outputs

- **Experiment 0**: prints the model response to stdout. Manually stored in `reponses/experiment0`
- **Experiment 1**: writes artifacts under `responses/experiment1/` (`response_*.json`, `report_*.md`).
---
- **Evaluation**: Takes report from `responses/experiment1/` and pictures from `assets/test_imgs/experiment1` and reference report from `assets/knowledge_base/original_reports` and rubric from `assets/knowledge_base/evaluation_docs` and generates a report that scores how well the generated report is.
---

## Additional Info
### Project Structure

```text
├── assets/
│   ├── knowledge_base/
│   │   ├── compliance_docs/          # Reference manuals (PDF)
│   │   ├── evaluation_docs           # Rubric (PDF)
│   │   ├── original_reports/         # Source reports (PDF)
│   │   ├── report_templates/         # Template (PDF/MD)
│   │   └── sample_reports/           # Style examples (PDF/MD)
│   └── test_imgs/
│       ├── experiment0/              # Single-image POC input
│       └── experiment1/              # Multi-image POC input
├── evaluation/                       # evaluation scripts
├── experiments/                       # Experiment implementations
├── llm/
│   ├── gemini/                        # Upload + prompt helpers
│   └── prompts/                       # Prompt templates
├── responses/                         # Generated artifacts / examples
├── src/
│   └── main.py                        # CLI entrypoint: selects experiment
├── utils/
│   ├── cli.py                         # argparse flags
│   ├── llm_client.py                  # provider client creation (.env loaded)
│   ├── file.py                        # persistence helpers
│   └── resolve_path.py                # repo-root relative path resolver
├── pyrightconfig.json
├── requirments.txt
└── README.md
```
---

### Output Format

The tag extraction prompts request a JSON list. Example (shape only):

```json
[
  {
    "image_name": "fresh_produce_1.png",
    "tags": ["Fungal growth/mold (NEEDS ATTENTION)", "Wetness/juice leakage (NEEDS ATTENTION)"],
    "location_desc": "Lower half of the image near the bagged produce.",
    "manual_ref": ["Page 4: '<quote>'"],
    "manual_ref_description": ["Why this reference applies."],
    "internet_ref_links": ["Search Query: USDA table grape storage temperature"],
    "internet_ref_description": ["Supporting standard details."]
  }
]
```

Examples are saved under `responses/` (e.g. `responses/experiment0/formated_response.json` and `responses/experiment1/`).

---

### Configuration

| Item | Location | Description |
|------|----------|-------------|
| API key | env / `.env` | `GOOGLE_API_KEY` for Gemini |
| Model | `utils/cli.py` | Default is `gemini-2.5-flash` (override with `-m/--model`) |
| Provider | `utils/cli.py` | Default is `google` (override with `-p/--provider`) |
| Prompts | `llm/prompts/prompts.py` | `refrigerated_cargo_prompt()`, `multi_image_tag_extraction_prompt_tagged()`, `report_generation_prompt_tagged()` |
| Assets | `experiments/*.py` | Asset paths under `assets/` used by each experiment |

---
