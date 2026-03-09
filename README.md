# Walmart Content Refiner with Compliance Guardrails

## Overview
This project reads a CSV file containing product information and generates **Walmart-compliant product content** using an LLM.

The script generates:

- Walmart Safe Title
- HTML Key Features (`<ul><li>`)
- Product Description (120–160 words)
- Meta Title (≤70 characters)
- Meta Description (≤160 characters)

It also checks rule compliance and records any issues in a **violations column**.

---

# Project Structure

```
walmart-content-refiner/
│
├── input/
│   └── walmart_content_refiner_input.csv
│
├── output/
│   └── walmart_content_refiner_output.csv
│
├── config.py
├── prompt_template.py
├── validator.py
├── refiner.py
└── run.py
```

---

# Requirements

- Python **3.9+**
- pip
- Ollama (for local LLM)

Python packages:

```
pandas
requests
```

Install dependencies:

```bash
pip install pandas requests
```

---

# Install Ollama (Local LLM)

Download Ollama:

https://ollama.com/download

After installation verify:

```bash
ollama --version
```

---

# Download the Model

Pull the **Llama3 model**:

```bash
ollama pull llama3
```

---

# Start the Ollama Server

Run:

```bash
ollama serve
```

The server will run on:

```
http://localhost:11434
```

Keep this terminal **running**.

---

# Prepare the Input File

Place the input CSV inside the **input folder**:

```
input/walmart_content_refiner_input.csv
```

Required columns:

| Column | Description |
|------|------|
| brand | Product brand |
| product_type | Product category |
| attributes | Product attributes |
| current_description | Existing description |
| current_bullets | Existing bullet points |

Example:

```
brand,product_type,attributes,current_description,current_bullets
BrandCo,Blender,"1200W motor, stainless blades","High power blender","Fast blending, durable blades"
```

---

# Run the Script

Execute the pipeline:

```bash
python run.py
```

The script will:

1. Read the input CSV
2. Send prompts to the LLM
3. Generate optimized Walmart content
4. Validate compliance rules
5. Save the output CSV

---

# Output File

After execution the generated file will be created:

```
output/walmart_content_refiner_output.csv
```

New columns added:

| Column | Description |
|------|------|
| walmart_title | Optimized product title |
| key_features_html | HTML bullet list |
| new_description | Generated description |
| meta_title | SEO meta title |
| meta_description | SEO meta description |
| violations | Any rule violations |

---

# Compliance Rules

The script enforces the following rules:

### Banned Words

The output must not contain:

```
cosplay
weapon
knife
UV
premium
perfect
```

### Bullet Rules

- Exactly **8 bullets**
- Each bullet **≤85 characters**
- HTML format required

### Description Rules

- Must be **120–160 words**
- No medical claims allowed

### SEO Limits

| Field | Limit |
|------|------|
| Meta Title | ≤70 characters |
| Meta Description | ≤160 characters |

---

# Troubleshooting

### Ollama connection error

If you see:

```
Connection refused localhost:11434
```

Make sure Ollama is running:

```bash
ollama serve
```

---

### JSON parsing error

If the model returns invalid JSON, the script extracts the JSON block automatically before parsing.

---

# Author

Walmart LLM Content Refinement Pipeline  
Python + Local LLM + Rule-based Compliance Guardrails