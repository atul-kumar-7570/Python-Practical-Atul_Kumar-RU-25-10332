# Name: Atul Kumar
# ERP : RU-25-10332
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, min_value=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if min_value is not None and value < min_value:
            print(f"  Number must be >= {min_value}.")
            continue
        return value


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prime_factors(n):
    factors = []
    d = 2
    while n > 1:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    return factors


def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return sum(int(d) ** power for d in digits) == n


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pyramid(rows):
    for i in range(1, rows + 1):
        line = " " * (rows - i)
        for j in range(1, i + 1):
            line += str(j) + " "
        print(line)


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD / LCM calculation")
        print("4. Numeric pyramid pattern")
        print("5. (Future option - coming soon)")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4", "5"):
            print("  Invalid choice, try again.")
            continue  # re-prompt on invalid choice

        if choice == "0":
            print("Goodbye!")
            break  # exit the program
        elif choice == "1":
            n = read_int("Enter a number (>= 2): ", 2)
            print(f"  Is {n} prime? {'Yes' if is_prime(n) else 'No'}")
            print(f"  Prime factors: {prime_factors(n)}")
        elif choice == "2":
            n = read_int("Enter a non-negative number: ", 0)
            print(f"  Armstrong number? {'Yes' if is_armstrong(n) else 'No'}")
            print(f"  Palindrome?       {'Yes' if is_palindrome(n) else 'No'}")
        elif choice == "3":
            a = read_int("Enter first number (>= 1): ", 1)
            b = read_int("Enter second number (>= 1): ", 1)
            g = gcd(a, b)
            print(f"  GCD = {g}")
            print(f"  LCM = {a * b // g}")
        elif choice == "4":
            rows = read_int("Enter number of rows (>= 1): ", 1)
            pyramid(rows)
        elif choice == "5":
            pass  # placeholder for a future option
            print("  This option is not implemented yet.")


if __name__ == "__main__":
    main()
