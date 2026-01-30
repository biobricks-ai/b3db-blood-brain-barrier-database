import requests
import os

def download_file(url, filepath):
    response = requests.get(url)
    response.raise_for_status()
    with open(filepath, 'wb') as f:
        f.write(response.content)

def main():
    url = "https://raw.githubusercontent.com/theochem/B3DB/main/B3DB/B3DB_classification.tsv"
    os.makedirs("download", exist_ok=True)
    destination = "download/data.tsv"
    print(f"Downloading {url} to {destination}")
    download_file(url, destination)

if __name__ == "__main__":
    main()
