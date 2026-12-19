# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 2 - Python Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b          # may raise ZeroDivisionError
def power(a, b): return math.pow(a, b)  # may raise OverflowError / ValueError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a): return math.log10(a)     # ValueError if a <= 0
def sin(a): return math.sin(math.radians(a))
def cos(a): return math.cos(math.radians(a))
def tan(a): return math.tan(math.radians(a))


BINARY = {"1": ("Add", add), "2": ("Subtract", sub), "3": ("Multiply", mul),
          "4": ("Divide", div), "5": ("Power", power)}
UNARY = {"6": ("Square root", sqrt), "7": ("Log10", log), "8": ("Sin (deg)", sin),
         "9": ("Cos (deg)", cos), "10": ("Tan (deg)", tan)}

history = []
stats = {"attempted": 0, "ok": 0, "failed": 0}


def main():
    while True:
        print("\n==== SCIENTIFIC CALCULATOR ====")
        for k, (n, _) in {**BINARY, **UNARY}.items():
            print(f"{k:>2}. {n}")
        print("11. Show history\n 0. Exit")
        choice = input("Choice: ").strip()
        if choice == "0":
            break
        if choice == "11":
            for i, h in enumerate(history, 1):
                print(f"  {i}. {h['op']}({', '.join(map(str, h['inputs']))}) = {h['result']}")
            if not history:
                print("  No history yet.")
            continue
        if choice not in BINARY and choice not in UNARY:
            print("  Invalid choice.")
            continue

        stats["attempted"] += 1
        try:
            if choice in BINARY:
                name, fn = BINARY[choice]
                inputs = (float(input("First number: ")), float(input("Second number: ")))
            else:
                name, fn = UNARY[choice]
                inputs = (float(input("Number: ")),)
            result = fn(*inputs)
        except NegativeSqrtError as e:
            stats["failed"] += 1
            print("  Custom error:", e)
        except ZeroDivisionError:
            stats["failed"] += 1
            print("  Error: division by zero is not allowed.")
        except OverflowError:
            stats["failed"] += 1
            print("  Error: result is too large.")
        except ValueError as e:
            stats["failed"] += 1
            print("  Error: invalid input or math domain error ->", e)
        else:
            stats["ok"] += 1
            result = round(result, 8)
            history.append({"op": name, "inputs": inputs, "result": result})
            print(f"  Result: {result}")
        finally:
            print(f"  [AUDIT] attempted={stats['attempted']} "
                  f"successful={stats['ok']} failed={stats['failed']}")


if __name__ == "__main__":
    main()
