import shutil
from datetime import datetime
from pathlib import Path

PROCESSED_DIR = Path("data/processed")
DATALAKE_DIR = Path("data/datalake")  # S3-style local lake


def ensure_dirs():
    DATALAKE_DIR.mkdir(parents=True, exist_ok=True)


def copy_with_partition(src_file: Path, dataset_name: str):
    # partition by load_date (like S3 partitions)
    load_date = datetime.now().strftime("%Y-%m-%d")
    target_dir = DATALAKE_DIR / dataset_name / f"load_date={load_date}"
    target_dir.mkdir(parents=True, exist_ok=True)

    target_file = target_dir / src_file.name
    shutil.copy2(src_file, target_file)
    print(f"✅ Loaded to lake: {target_file}")


def main():
    ensure_dirs()

    for name in ["customers", "products", "orders"]:
        src = PROCESSED_DIR / f"{name}.csv"
        if not src.exists():
            raise FileNotFoundError(f"Missing file: {src}. Run transform step first.")

        copy_with_partition(src, name)

    print("🎉 Load step completed (local data lake)!")


if __name__ == "__main__":
    main()