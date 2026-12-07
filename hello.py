import argparse


def main():
    parser = argparse.ArgumentParser(description="向指定的人打招呼")
    parser.add_argument("name", nargs="?", default="世界", help="要问候的名字")
    args = parser.parse_args()
    print(f"你好，{args.name}！")


if __name__ == "__main__":
    main()
