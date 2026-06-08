from src.build_dataset import build_initial_dataset
from src.prepare_finetune_dataset import prepare_finetune_dataset


def main():
    print("Persian Tech Support LLM")
    print("1. Build initial dataset")
    print("2. Prepare fine-tuning dataset")

    choice = input("Choose an option: ")

    if choice == "1":
        build_initial_dataset()
    elif choice == "2":
        prepare_finetune_dataset()
    else:
        print("Invalid option.")


if __name__ == "__main__":
    main()
