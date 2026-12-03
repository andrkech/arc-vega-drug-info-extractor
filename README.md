# ARC Vega Drug Info Extractor — Open Clinical Dataset & Schemas

**Structured Clinical Knowledge Dataset & Regulatory SmPC Schemas Generated on EuroHPC Vega**

Developed by the **Institute for Language and Speech Processing (ILSP)** at the **Athena Research and Innovation Center (Athens, Greece)** under EuroHPC Development Access grant **`2025D12-161`**.

---

## ⚠️ Research & Scientific Disclaimer

> **IMPORTANT CLINICAL NOTICE:**  
> This dataset and accompanying schemas were generated via artificial intelligence and open foundation language models strictly for **computational research, natural language processing benchmarks, and scientific evaluation purposes**.  
> **DO NOT USE AS A CLINICAL STANDARD OR MEDICAL ADVICE.**  
> The extracted structured data does not constitute medical guidance, diagnostic assistance, or a certified pharmaceutical formulary. It must not be used as a primary clinical reference for prescribing, dispensing, or administering medicinal products. Always refer to authoritative regulatory agencies (such as the UK MHRA, EMA, or FDA) and official healthcare professional compendia.

---

## 🏛️ EuroHPC JU Funding Acknowledgement

This project received computing access on the **HPC Vega** supercomputer (IZUM, Slovenia) through the **European High Performance Computing Joint Undertaking (EuroHPC JU)**:

> *The acquisition and operation of HPC Vega is funded jointly by the EuroHPC Joint Undertaking, through the European Union's Connecting Europe Facility and the Horizon 2020 research and innovation program, as well as the Participating State Slovenia. The operation HPC RIVR is partly co-funded by the European Union through the European Regional Development Fund and by the Ministry for Science, Education and Sport of the Republic of Slovenia.*
>
> *We acknowledge the European High Performance Computing Joint Undertaking (EuroHPC JU) for awarding this project access to the EuroHPC supercomputer Vega, hosted by IZUM (Slovenia), under Development Access grant agreement No **2025D12-161**.*

---

## 🌟 Dataset Overview

Summary of Product Characteristics (SmPCs) are official regulatory documents providing healthcare professionals with structured guidance on medicinal products. Because these documents are published in heterogeneous narrative and tabular layouts, automated clinical NLP research requires standardized, machine-readable representations.

Under EuroHPC Development Access grant `2025D12-161`, open-weights medical language models (`google/medgemma-27b-it`) were benchmarked and deployed on HPC Vega's NVIDIA A100 multi-GPU partition to extract structured JSON representations across **2,198 drug clusters** and **7 core regulatory clinical sections**:

| Section | Regulatory Clinical Domain | Schema File |
| :---: | :--- | :--- |
| **4.1** | **Therapeutic Indications** | [`schemas/indications.json`](schemas/indications.json) |
| **4.2** | **Posology & Administration** | [`schemas/dosages.json`](schemas/dosages.json) |
| **4.3** | **Contraindications** | [`schemas/contraindications.json`](schemas/contraindications.json) |
| **4.4** | **Special Warnings & Precautions** | [`schemas/warnings.json`](schemas/warnings.json) |
| **4.5** | **Interactions** | [`schemas/interactions.json`](schemas/interactions.json) |
| **4.6** | **Pregnancy & Lactation** | [`schemas/pregnancy.json`](schemas/pregnancy.json) |
| **4.8** | **Undesirable Effects (ADRs)** | [`schemas/side_effects.json`](schemas/side_effects.json) |

---

## 📊 Downloading the Extracted Dataset (2,198 Drug Clusters)

The full structured corpus (`mhra_clusters_medgemma_27b.zip`, ~5.3 MB compressed / ~29.4 MB uncompressed across 2,198 drug clusters and 15,000+ clinical sections) is distributed via **GitHub Releases** under tag **`v1.0.0`**.

### Option A: Direct Download
Download `mhra_clusters_medgemma_27b.zip` directly from the **Releases** section of this repository.

### Option B: Download Script
```bash
python scripts/download_dataset.py --url <RELEASE_ASSET_URL>
```

---

## 📁 Repository Contents

```text
arc-vega-drug-info-extractor/
├── schemas/                     # Formal JSON schemas for regulatory SmPC sections (4.1–4.8)
├── scripts/
│   └── download_dataset.py      # Utility to download & unpack the release dataset
├── LICENSE                      # Open-source / open-data license
└── README.md                    # Dataset card, disclaimer, and EuroHPC acknowledgement
```

---

## 📜 License

The schemas and accompanying documentation are released under the **Apache License 2.0** (see [LICENSE](LICENSE)). The extracted research dataset is provided for scientific and educational research purposes under **CC-BY 4.0** subject to the clinical disclaimer above.
