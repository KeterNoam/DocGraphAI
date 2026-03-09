import os
import json

from app.services.pdf_parser import extract_text_from_pdf
from app.services.ai_extractor import extract_invoice_data
from app.services.graph_builder import build_graph
from app.services.validator import validate_invoice


INPUT_FOLDER = "documents"
GRAPH_FOLDER = "graphs"
REPORT_FOLDER = "reports"


def process_document(file_name):

    file_path = os.path.join(INPUT_FOLDER, file_name)

    print("Processing:", file_name)

    text = extract_text_from_pdf(file_path)

    data = extract_invoice_data(text)

    graph = build_graph(data)

    validation = validate_invoice(data)

    graph_file = file_name.replace(".pdf", "_graph.json")
    report_file = file_name.replace(".pdf", "_report.json")

    with open(os.path.join(GRAPH_FOLDER, graph_file), "w") as f:
        json.dump(graph, f, indent=4)

    with open(os.path.join(REPORT_FOLDER, report_file), "w") as f:
        json.dump(validation, f, indent=4)


def main():

    for file in os.listdir(INPUT_FOLDER):

        if file.endswith(".pdf"):
            process_document(file)


if __name__ == "__main__":
    main()