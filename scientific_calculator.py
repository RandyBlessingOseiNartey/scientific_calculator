
import math
import cmath # For complex numbers in quadratic solver

class ScientificCalculator:
    """
    A scientific calculator implemented in Python,
    based on the structure of the provided C++ code.
    """

    def __init__(self):
        """Initializes the calculator."""
        self.username = ""
        # Operations are now handled by dedicated methods for each category
        # self.operations = {} # Not used in the same way as before

    def _get_float_input(self, prompt):
        """Helper function to get a floating-point number from the user."""
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

    def _get_int_input(self, prompt):
        """Helper function to get an integer from the user."""
        while True:
            try:
                return int(input(prompt))
            except ValueError:
                print("Invalid input. Please enter an integer value.")

    def _get_operator_input(self, prompt, valid_operators):
        """Helper function to get a valid operator from the user."""
        while True:
            op = input(prompt).strip()
            if op in valid_operators:
                return op
            else:
                print(f"Invalid operator. Please choose from: {', '.join(valid_operators)}")

    # --- Category Handlers ---

    def _handle_arithmetic_operations(self):
        """Handles basic arithmetic operations."""
        print("\n--- Arithmetic Operations ---")
        op = self._get_operator_input("Enter operator (+, -, *, /): ", ['+', '-', '*', '/'])
        num1 = self._get_float_input(f"Enter first number: ")
        num2 = self._get_float_input(f"Enter second number: ")

        result = None
        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 == 0:
                print("Error: Division by zero.")
                return
            result = num1 / num2

        print(f"Result: {num1} {op} {num2} = {result}")

    def _handle_other_functions(self):
        """Handles other mathematical functions like sqrt, cbrt, log, etc."""
        print("\n--- Other Functions ---")
        print("  a) sqrt(x)  - Square root")
        print("  b) cbrt(x)  - Cube root")
        print("  c) log(x)   - Natural logarithm (base e)")
        print("  d) log10(x) - Base-10 logarithm")
        print("  e) inverse(x)- 1/x")
        print("  f) pow(x,y) - x to the power of y")
        print("  g) round(x) - Round to nearest integer")

        choice = input("Choose function (a-g): ").strip().lower()
        result = None

        if choice == 'a': # sqrt(x)
            x = self._get_float_input("Enter value for x: ")
            if x < 0:
                print("Error: Square root of negative number is undefined in real numbers.")
            else:
                result = math.sqrt(x)
        elif choice == 'b': # cbrt(x)
            x = self._get_float_input("Enter value for x: ")
            result = x**(1/3) # Or math.cbrt(x) in Python 3.11+
        elif choice == 'c': # log(x)
            x = self._get_float_input("Enter value for x: ")
            if x <= 0:
                print("Error: Natural logarithm is undefined for non-positive values.")
            else:
                result = math.log(x)
        elif choice == 'd': # log10(x)
            x = self._get_float_input("Enter value for x: ")
            if x <= 0:
                print("Error: Base-10 logarithm is undefined for non-positive values.")
            else:
                result = math.log10(x)
        elif choice == 'e': # inverse(x)
            x = self._get_float_input("Enter value for x: ")
            if x == 0:
                print("Error: Inverse of zero (1/0) is undefined.")
            else:
                result = 1/x
        elif choice == 'f': # pow(x,y)
            x = self._get_float_input("Enter base (x): ")
            y = self._get_float_input("Enter exponent (y): ")
            try:
                result = math.pow(x,y)
            except ValueError:
                print("Error: Math domain error (e.g., negative base to fractional power).")
            except OverflowError:
                print("Error: Result too large.")
        elif choice == 'g': # round(x)
            x = self._get_float_input("Enter value for x: ")
            result = round(x)
        else:
            print("Invalid choice for 'Other Functions'.")
            return

        if result is not None:
            print(f"Result: {result}")

    def _handle_equations(self):
        """Handles equation solving."""
        print("\n--- Equation Solvers ---")
        print("  a) Solve 2 simultaneous linear equations (aX + bY + c = 0, dX + eY + f = 0)")
        print("  b) Solve 3 simultaneous linear equations (aX + bY + cZ + d = 0, ...)")
        print("  c) Solve quadratic equation (aX^2 + bX + c = 0)")
        choice = input("Choose equation type (a-c): ").strip().lower()

        if choice == 'a':
            self._solve_two_var_equations()
        elif choice == 'b':
            self._solve_three_var_equations()
        elif choice == 'c':
            self._solve_quadratic_equation()
        else:
            print("Invalid choice for 'Equations'.")

    def _solve_quadratic_equation(self):
        print("\nSolving: aX^2 + bX + c = 0")
        a = self._get_float_input("Enter coefficient a: ")
        b = self._get_float_input("Enter coefficient b: ")
        c = self._get_float_input("Enter coefficient c: ")

        if a == 0:
            if b == 0:
                if c == 0:
                    print("Result: Infinite solutions (0 = 0).")
                else:
                    print(f"Result: No solution ({c} = 0 is false).")
            else: # Linear equation: bX + c = 0
                x = -c / b
                print(f"Result: This is a linear equation. X = {x}")
            return

        delta = (b**2) - (4*a*c) # Discriminant: b^2 - 4ac

        if delta >= 0: # Real roots
            x1 = (-b + math.sqrt(delta)) / (2*a)
            x2 = (-b - math.sqrt(delta)) / (2*a)
            if delta == 0:
                print(f"Result: One real root (repeated): X = {x1}")
            else:
                print(f"Result: Two real roots: X1 = {x1}, X2 = {x2}")
        else: # Complex roots
            x1 = (-b + cmath.sqrt(delta)) / (2*a)
            x2 = (-b - cmath.sqrt(delta)) / (2*a)
            print(f"Result: Two complex roots: X1 = {x1}, X2 = {x2}")

    def _solve_two_var_equations(self):
        print("\nSolving two simultaneous linear equations:")
        print("Eq1: a1*X + b1*Y + c1 = 0")
        print("Eq2: a2*X + b2*Y + c2 = 0")

        a1 = self._get_float_input("Enter a1: ")
        b1 = self._get_float_input("Enter b1: ")
        c1 = self._get_float_input("Enter c1: ")
        a2 = self._get_float_input("Enter a2: ")
        b2 = self._get_float_input("Enter b2: ")
        c2 = self._get_float_input("Enter c2: ")

        # Equations are a1*X + b1*Y = -c1 and a2*X + b2*Y = -c2
        # Using Cramer's Rule:
        # D = a1*b2 - a2*b1
        # Dx = (-c1)*b2 - (-c2)*b1 = c2*b1 - c1*b2
        # Dy = a1*(-c2) - a2*(-c1) = a2*c1 - a1*c2

        determinant = a1 * b2 - a2 * b1

        if determinant == 0:
            # Check for no solution or infinite solutions
            if (a1 / a2 if a2 != 0 else float('inf')) == \
               (b1 / b2 if b2 != 0 else float('inf')) == \
               (-c1 / -c2 if c2 != 0 else float('inf')): # Check if c1/c2 matches for infinite
                 print("Result: Infinite solutions (lines are coincident).")
            elif (a1 * c2 - a2 * c1 == 0) and (b1 *c2 - b2*c1 == 0): # A more robust check for infinite solutions
                 # If a1/a2 = b1/b2 = c1/c2 (handling zeros)
                 # e.g. 0x + 0y = 0 vs 0x + 0y = 5
                 if (a1*b2 - a2*b1 == 0) and (a1*c2 - a2*c1 == 0) and (b1*c2 - b2*c1 == 0): # Check if all determinants are zero
                     if a1==0 and b1==0 and c1!=0: # 0 = non-zero
                         print("Result: No solution (e.g. 0X + 0Y = 5).")
                     elif a2==0 and b2==0 and c2!=0:
                         print("Result: No solution (e.g. 0X + 0Y = 5).")
                     else:
                         print("Result: Infinite solutions (lines are coincident).")
                 else:
                     print("Result: No solution (lines are parallel and distinct).")

            else: # For D=0, if Dx or Dy is non-zero, no solution. If all zero, infinite.
                # This case is tricky, better to check if lines are parallel and distinct or coincident.
                # If a1/a2 = b1/b2 != c1/c2 (after moving c to RHS) -> parallel, no solution
                # If a1/a2 = b1/b2 = c1/c2 -> coincident, infinite solutions
                # Simplified check:
                if (a1 * b2 - a2 * b1 == 0) and (a1 * (-c2) - a2 * (-c1) != 0 or (-c1) * b2 - (-c2) * b1 != 0):
                     print("Result: No solution (lines are parallel and distinct).")
                else: # This includes the 0=0 case or fully proportional equations
                     print("Result: Infinite solutions (lines are coincident) or no solution if inconsistent (e.g. 0x+0y=5).")
                     print("   (Further check needed for specific inconsistent cases like 0x+0y=k where k!=0)")
        else:
            x = ((-c1) * b2 - (-c2) * b1) / determinant
            y = (a1 * (-c2) - a2 * (-c1)) / determinant
            print(f"Result: X = {x}, Y = {y}")

    def _solve_three_var_equations(self):
        print("\nSolving three simultaneous linear equations:")
        print("Eq1: a1*X + b1*Y + c1*Z + d1 = 0  => a1*X + b1*Y + c1*Z = -d1")
        print("Eq2: a2*X + b2*Y + c2*Z + d2 = 0  => a2*X + b2*Y + c2*Z = -d2")
        print("Eq3: a3*X + b3*Y + c3*Z + d3 = 0  => a3*X + b3*Y + c3*Z = -d3")

        a1 = self._get_float_input("Enter a1: ")
        b1 = self._get_float_input("Enter b1: ")
        c1 = self._get_float_input("Enter c1: ")
        d1_const = self._get_float_input("Enter d1 (constant): ")
        k1 = -d1_const

        a2 = self._get_float_input("Enter a2: ")
        b2 = self._get_float_input("Enter b2: ")
        c2 = self._get_float_input("Enter c2: ")
        d2_const = self._get_float_input("Enter d2 (constant): ")
        k2 = -d2_const

        a3 = self._get_float_input("Enter a3: ")
        b3 = self._get_float_input("Enter b3: ")
        c3 = self._get_float_input("Enter c3: ")
        d3_const = self._get_float_input("Enter d3 (constant): ")
        k3 = -d3_const

        # Cramer's Rule for 3x3 system
        # D = |a1 b1 c1|
        #     |a2 b2 c2|
        #     |a3 b3 c3|
        D = a1*(b2*c3 - b3*c2) - b1*(a2*c3 - a3*c2) + c1*(a2*b3 - a3*b2)

        if D == 0:
            print("Result: No unique solution (determinant is zero). System may have no solutions or infinitely many solutions.")
            # A full analysis for no/infinite solutions is complex here without matrix rank analysis.
            return

        # Dx = |k1 b1 c1|
        #      |k2 b2 c2|
        #      |k3 b3 c3|
        Dx = k1*(b2*c3 - b3*c2) - b1*(k2*c3 - k3*c2) + c1*(k2*b3 - k3*b2)

        # Dy = |a1 k1 c1|
        #      |a2 k2 c2|
        #      |a3 k3 c3|
        Dy = a1*(k2*c3 - k3*c2) - k1*(a2*c3 - a3*c2) + c1*(a2*k3 - a3*k2)

        # Dz = |a1 b1 k1|
        #      |a2 b2 k2|
        #      |a3 b3 k3|
        Dz = a1*(b2*k3 - b3*k2) - b1*(a2*k3 - a3*k2) + k1*(a2*b3 - a3*b2)

        x = Dx / D
        y = Dy / D
        z = Dz / D
        print(f"Result: X = {x}, Y = {y}, Z = {z}")

    def _handle_trigonometric_functions(self):
        """Handles trigonometric functions. Angles are in RADIANS."""
        print("\n--- Trigonometric Functions (Angles in RADIANS) ---")
        print("  a) acos(x)  - Arc cosine")
        print("  b) asin(x)  - Arc sine")
        print("  c) atan(x)  - Arc tangent")
        print("  d) cos(x)   - Cosine")
        print("  e) cosh(x)  - Hyperbolic cosine")
        print("  f) sin(x)   - Sine")
        print("  g) sinh(x)  - Hyperbolic sine")
        print("  h) tan(x)   - Tangent")
        print("  i) tanh(x)  - Hyperbolic tangent") # Added for completeness

        choice = input("Choose function (a-i): ").strip().lower()
        result = None
        x = None # Initialize x

        # Functions requiring input x
        if choice in ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']:
            x = self._get_float_input("Enter value for x (angle in radians for sin/cos/tan, value for asin/acos/atan): ")

        if choice == 'a': # acos(x)
            if not -1 <= x <= 1: print("Error: acos(x) input must be between -1 and 1.")
            else: result = math.acos(x)
        elif choice == 'b': # asin(x)
            if not -1 <= x <= 1: print("Error: asin(x) input must be between -1 and 1.")
            else: result = math.asin(x)
        elif choice == 'c': # atan(x)
            result = math.atan(x)
        elif choice == 'd': # cos(x)
            result = math.cos(x)
        elif choice == 'e': # cosh(x)
            result = math.cosh(x)
        elif choice == 'f': # sin(x)
            result = math.sin(x)
        elif choice == 'g': # sinh(x)
            result = math.sinh(x)
        elif choice == 'h': # tan(x)
            # Check for undefined cases like pi/2, 3pi/2 etc.
            # (x % math.pi) can be close to math.pi/2
            if math.isclose(math.cos(x), 0.0): # More robust check for tan undefined
                 print("Error: Tangent is undefined for this angle (cos(x) is close to 0).")
            else:
                 result = math.tan(x)
        elif choice == 'i': # tanh(x)
            result = math.tanh(x)
        else:
            print("Invalid choice for 'Trigonometric Functions'.")
            return

        if result is not None:
            print(f"Result: {result} (radians if it's an angle)")

    def _handle_matrices(self):
        """Handles matrix operations."""
        print("\n--- Matrix Operations ---")
        print("  a) Multiply 1x2 matrix by 2x1 matrix")
        print("  b) Multiply 2x2 matrix by 2x2 matrix")
        print("  c) Multiply 2x2 matrix by 2x1 matrix")
        print("  d) Multiply 1x2 matrix by 2x2 matrix")
        choice = input("Choose matrix operation (a-d): ").strip().lower()

        if choice == 'a': self._matrix_mult_1x2_by_2x1()
        elif choice == 'b': self._matrix_mult_2x2_by_2x2()
        elif choice == 'c': self._matrix_mult_2x2_by_2x1()
        elif choice == 'd': self._matrix_mult_1x2_by_2x2()
        else: print("Invalid choice for 'Matrix Operations'.")

    def _input_matrix(self, rows, cols, name="matrix"):
        print(f"Enter elements for {name} ({rows}x{cols}):")
        matrix = []
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(self._get_int_input(f"Enter element at row {i+1}, col {j+1}: "))
            matrix.append(row)
        return matrix

    def _print_matrix(self, matrix, name="Resulting matrix"):
        print(f"\n{name}:")
        if not matrix:
            print("[] (Empty)")
            return
        if not isinstance(matrix[0], list): # For 1x1 result which might be a single number
            if isinstance(matrix, list) and len(matrix) == 1 and isinstance(matrix[0], (int, float)): # e.g. [[value]]
                 print(f"  [ {matrix[0]} ]")
                 return
            elif isinstance(matrix, (int, float)): # e.g. value
                 print(f"  [ {matrix} ] (1x1)")
                 return


        for row in matrix:
            print("  " + " ".join(map(str, row)))


    def _matrix_mult_1x2_by_2x1(self):
        m1 = self._input_matrix(1, 2, "1x2 Matrix (A)") # [[a, b]]
        m2 = self._input_matrix(2, 1, "2x1 Matrix (B)") # [[c], [d]]
        # Result is 1x1: [[a*c + b*d]]
        result_val = m1[0][0] * m2[0][0] + m1[0][1] * m2[1][0]
        self._print_matrix([[result_val]], "Resulting 1x1 Matrix (A * B)")

    def _matrix_mult_2x2_by_2x2(self):
        m1 = self._input_matrix(2, 2, "First 2x2 Matrix (A)")   # [[a,b],[c,d]]
        m2 = self._input_matrix(2, 2, "Second 2x2 Matrix (B)") # [[e,f],[g,h]]
        # Result is 2x2: [[ae+bg, af+bh], [ce+dg, cf+dh]]
        res_matrix = [[0,0], [0,0]]
        res_matrix[0][0] = m1[0][0]*m2[0][0] + m1[0][1]*m2[1][0]
        res_matrix[0][1] = m1[0][0]*m2[0][1] + m1[0][1]*m2[1][1]
        res_matrix[1][0] = m1[1][0]*m2[0][0] + m1[1][1]*m2[1][0]
        res_matrix[1][1] = m1[1][0]*m2[0][1] + m1[1][1]*m2[1][1]
        self._print_matrix(res_matrix, "Resulting 2x2 Matrix (A * B)")

    def _matrix_mult_2x2_by_2x1(self):
        m1 = self._input_matrix(2, 2, "2x2 Matrix (A)") # [[a,b],[c,d]]
        m2 = self._input_matrix(2, 1, "2x1 Matrix (B)") # [[e],[f]]
        # Result is 2x1: [[ae+bf], [ce+df]]
        res_matrix = [[0], [0]]
        res_matrix[0][0] = m1[0][0]*m2[0][0] + m1[0][1]*m2[1][0]
        res_matrix[1][0] = m1[1][0]*m2[0][0] + m1[1][1]*m2[1][0]
        self._print_matrix(res_matrix, "Resulting 2x1 Matrix (A * B)")

    def _matrix_mult_1x2_by_2x2(self):
        m1 = self._input_matrix(1, 2, "1x2 Matrix (A)") # [[a,b]]
        m2 = self._input_matrix(2, 2, "2x2 Matrix (B)") # [[c,d],[e,f]]
        # Result is 1x2: [[ac+be, ad+bf]]
        res_matrix = [[0,0]]
        res_matrix[0][0] = m1[0][0]*m2[0][0] + m1[0][1]*m2[1][0]
        res_matrix[0][1] = m1[0][0]*m2[0][1] + m1[0][1]*m2[1][1]
        self._print_matrix(res_matrix, "Resulting 1x2 Matrix (A * B)")

    # --- Main Loop ---
    def run(self):
        """Runs the main calculator loop."""
        self.username = input("Enter your full username: ").strip()
        print(f"Hello, {self.username}!")

        while True:
            print("\n--- Calculator Main Menu ---")
            print("Enter mode of operation:")
            print("  a) Arithmetic operations")
            print("  b) Other functions (sqrt, log, power, etc.)")
            print("  c) Equations (quadratic, simultaneous)")
            print("  d) Trigonometric functions (angles in RADIANS)")
            print("  e) Matrices")
            print("  q) Quit")

            choice = input("Choose mode (a-e, or q to quit): ").strip().lower()
            print("-" * 30)

            if choice == 'a':
                self._handle_arithmetic_operations()
            elif choice == 'b':
                self._handle_other_functions()
            elif choice == 'c':
                self._handle_equations()
            elif choice == 'd':
                self._handle_trigonometric_functions()
            elif choice == 'e':
                self._handle_matrices()
            elif choice == 'q':
                print(f"Goodbye, {self.username}!")
                break
            else:
                print("Invalid mode selected. Please choose from the options above.")

if __name__ == "__main__":
    calculator = ScientificCalculator()
    calculator.run()