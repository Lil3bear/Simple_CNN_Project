import argparse
from train import train_model
from test import test_model

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--train", action="store_true", help="Train the model")
    parser.add_argument("--test", action="store_true", help="Test the model")
    args = parser.parse_args()

    if args.train:
        train_model()
    elif args.test:
        test_model()
    else:
        print("❗ 请使用 --train 或 --test 参数运行，例如：")
        print("python main.py --train")
        print("python main.py --test")
