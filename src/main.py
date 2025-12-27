from tqdm import tqdm
import time

def main():
    print("Progress bar demo:")
    for i in tqdm(range(5), desc="Processing"):
        time.sleep(0.5)
    print("Done!")

if __name__ == "__main__":
    main()