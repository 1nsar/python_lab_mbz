import sys
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(levelname)s: %(message)s',
    stream=sys.stdout,
)

def main():
    valid_numbers = []
    total_lines = 0
    skipped_count = 0

    logging.info("Starting to process numbers from stdin...")

    try:
        for line in sys.stdin:
            total_lines += 1
            raw_line = line.strip()

            if not raw_line:
                skipped_count += 1
                continue

            try:
                number = int(raw_line)
            except ValueError as e:
                skipped_count += 1
                logging.warning(f"Skipped malformed line '{raw_line}': Not a valid integer!!")
            else:
                valid_numbers.append(number)

    finally:
        parsed_count = len(valid_numbers)

        if parsed_count > 0:
            count_stat = parsed_count
            sum_stat = sum(valid_numbers)
            mean_stat = sum_stat / count_stat
            min_stat = min(valid_numbers)
            max_stat = max(valid_numbers)
        else:
            count_stat, sum_stat, mean_stat, min_stat, max_stat = (0, 0, 'N/A', 'N/A', 'N/A')

        summary = (
            f"\n--- Report ---\n"
            f"Total lines processed: {total_lines}\n"
            f"Successfully parsed:   {parsed_count}\n"
            f"Skipped lines:         {skipped_count}\n"
            f"--------------------------\n"
            f"Statistics for valid numbers:\n"
            f"  Count: {count_stat}\n"
            f"  Sum:   {sum_stat}\n"
            f"  Min:   {min_stat}\n"
            f"  Max:   {max_stat}\n"
            f"  Mean:  {mean_stat:.2f}" if isinstance(mean_stat, float) else f"  Mean:  {mean_stat}"
        )

        print(summary)
        logging.info("Done processing numbers!")

if __name__ == "__main__":
    main()
