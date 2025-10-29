import logging 
import sys 

logging.basicConfig (
    level=logging.INFO, 
    format='%(asctime)s-%(levelname)s-%(message)s',
    stream=sys.stdout 
)

logger = logging.getLogger(__name__)

def calculate(op, a, b):
    if op == 'add':
        return a + b 
    if op == 'sub': 
        return a - b 
    if op == 'mul': 
        return a * b 
    if op == 'div':
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed.") 
        return a / b 
    raise ValueError(f"Unsupperted operation: '{op}")


def process_line(line): 
    try: 
        parts = line.strip().split() 
        if len(parts) != 3: 
            raise ValueError("Input must be in the format: <operation> <num1> <num2>") 
        
        op, a_str, b_str = parts 
        a = float(a_str)
        b = float(b_str)

        result = calculate(op, a, b)

    except (ValueError, ZeroDivisionError) as e: 
        logger.waring(f"Invalid input on line '{line.strip()}: {e}'")

    except Exception: 
        logger.exception(f"An unexpected error on line '{line.strip()}'.")

    else: 
        print(f"Result: {result}")

    finally: 
        logger.info("Processed line: {line.strip}")

def main(): 
    
    logger.info("Starting safe calculator, reading from stdin.")
    for line in sys.stdin: 
        pass
    logger.info("Safe calculator finished") 

if __name__ == "__main__": 
    main() 
