import pandas as pd
from refiner import generate_content
from validator import validate_output

INPUT_FILE = "input/walmart_content_refiner_input.csv"
OUTPUT_FILE = "output/walmart_content_refiner_output.csv"


def process():

    df = pd.read_csv(INPUT_FILE)

    titles = []
    bullets = []
    descs = []
    meta_titles = []
    meta_descs = []
    violations_list = []

    for _, row in df.iterrows():

        result = generate_content(row)

        violations = validate_output(result)

        titles.append(result["title"])
        bullets.append(result["bullets_html"])
        descs.append(result["description"])
        meta_titles.append(result["meta_title"])
        meta_descs.append(result["meta_description"])
        violations_list.append(",".join(violations))

    df["walmart_title"] = titles
    df["key_features_html"] = bullets
    df["new_description"] = descs
    df["meta_title"] = meta_titles
    df["meta_description"] = meta_descs
    df["violations"] = violations_list

    df.to_csv(OUTPUT_FILE, index=False)

    print("CSV generated successfully")


if __name__ == "__main__":
    process()