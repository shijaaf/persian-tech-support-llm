from src.build_dataset import build_initial_dataset
from src.prepare_finetune_dataset import prepare_finetune_dataset
from src.validate_dataset import validate_dataset


def main():
    print("Persian Tech Support LLM")
    print("1. Build initial dataset")
    print("2. Prepare fine-tuning dataset")
    print("3. Validate dataset")

    choice = input("Choose an option: ")

    if choice == "1":
        build_initial_dataset()
    elif choice == "2":
        prepare_finetune_dataset()
    elif choice == "3":
        validate_dataset()
    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()
