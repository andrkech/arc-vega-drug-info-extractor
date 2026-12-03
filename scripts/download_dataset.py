"""
Dataset Download Utility for ARC Vega Drug Info Extractor.
Downloads the release dataset of 2,198 structured clinical drug clusters.
"""

import os
import sys
import argparse
import urllib.request
import tarfile
import zipfile

DATASET_RELEASE_URL = "https://github.com/andrkech/arc-vega-drug-info-extractor/releases/download/v1.0.0/mhra_clusters_medgemma_27b.zip"
DEFAULT_DEST_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "extracted_dataset"))

def download_and_extract(url: str, dest_dir: str):
    os.makedirs(dest_dir, exist_ok=True)
    archive_name = os.path.basename(url)
    archive_path = os.path.join(dest_dir, archive_name)

    print(f"Downloading dataset from: {url}")
    print(f"Target destination: {dest_dir}")
    
    try:
        urllib.request.urlretrieve(url, archive_path)
        print("Download complete. Extracting archive...")
        
        if archive_name.endswith(".zip"):
            with zipfile.ZipFile(archive_path, 'r') as zip_ref:
                zip_ref.extractall(dest_dir)
        elif archive_name.endswith((".tar.gz", ".tgz")):
            with tarfile.open(archive_path, "r:gz") as tar_ref:
                tar_ref.extractall(dest_dir)
        
        print(f"Dataset successfully unpacked into: {dest_dir}")
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        print("Note: If the release asset has not yet been published to the repository URL,")
        print("please ensure the GitHub release v1.0.0 is created and the dataset archive is attached.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download ARC Vega Extracted Clinical Dataset")
    parser.add_argument("--url", default=DATASET_RELEASE_URL, help="Custom release asset download URL")
    parser.add_argument("--dest", default=DEFAULT_DEST_DIR, help="Target destination directory")
    args = parser.parse_args()

    download_and_extract(args.url, args.dest)
