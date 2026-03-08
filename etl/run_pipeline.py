from extract_api_data import main as extract_main
from transform_data import main as transform_main
from load_to_datalake import main as load_main


def main():
    print("Running Extract Step...")
    extract_main()

    print("Running Transform Step...")
    transform_main()

    print("Running Load Step...")
    load_main()

    print("FULL PIPELINE COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()