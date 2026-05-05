from evaluation.judge_llm import evaluate_reports
from utils.file import load_file_text, write_to_file
from utils.llm_client import getLLMClient
from dotenv import load_dotenv

load_dotenv()

reference_path = "assets/knowledge_base/original_reports/report1.pdf"
pics = "assets/test_imgs/experiment1"
generated_path = "responses/experiment1/report_8aedc_2026_02_22_gemini-2.5-flash.md"

reference_text = load_file_text(reference_path)
generated_text = load_file_text(generated_path)

client = getLLMClient("google")

result = evaluate_reports(reference_text, generated_text, pics, client)

output_path = "results/eval_output.md"
write_to_file(output_path, result)

print(f"Saved evaluation to {output_path}")
