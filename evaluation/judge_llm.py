import os
from utils.llm_client import getLLMClient
from .rubric_loader import upload_rubric
from llm.gemini.utils import (
    upload_file_to_server_sync,
    prompt_with_multi_image_with_context
)

from llm.prompts.prompts import evaluate_reports_prompt
from concurrent.futures import ThreadPoolExecutor


def upload_pics_folder(folder_path, client):
    uploaded_images = []

    files = [
        os.path.join(folder_path, f)
        for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    ]

    def upload(path):
        result, error = upload_file_to_server_sync(
            path=path,
            image_name_model_id=os.path.basename(path),
            client=client
        )

        if error:
            print(f"Upload failed for {path}: {error}")
            return None

        return result["result"]
    
    # Todo: Move this function to a batch upload Util for resuse Later
    with ThreadPoolExecutor() as executor:
        results = executor.map(upload, files)

    for r in results:
        if r is not None:
            uploaded_images.append(r)
        else:
            print("the results are empty ...  something went wrong")

    return uploaded_images


def evaluate_reports(reference_report, generated_report, pics, client):
    client = getLLMClient("google")
    rubric_file = upload_rubric()
    prompt = evaluate_reports_prompt(reference_report, generated_report)
    pics = upload_pics_folder(pics, client)

    response, error = prompt_with_multi_image_with_context(
        client=client,
        prompt=prompt,
        context_files=[rubric_file],
        image_files=pics,
        model_name="gemini-2.5-flash"
    )

    if error:
        raise Exception(error)

    return response.text
