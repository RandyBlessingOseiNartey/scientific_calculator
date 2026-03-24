# 🧮 Scientific Calculator (Python)

A **command-line scientific calculator** built in Python that supports a wide range of mathematical operations including arithmetic, trigonometry, equation solving, and matrix computations.

---

## 📌 Features

### 🔢 Arithmetic Operations

* Addition, subtraction, multiplication, division
* Handles division by zero errors gracefully

### 📐 Other Mathematical Functions

* Square root (`sqrt`)
* Cube root (`cbrt`)
* Natural logarithm (`log`)
* Base-10 logarithm (`log10`)
* Inverse (`1/x`)
* Power (`x^y`)
* Rounding

### 📊 Equation Solvers

* **Quadratic equations** (real and complex roots)
* **Two simultaneous linear equations**
* **Three simultaneous linear equations** (using Cramer's Rule)

### 📏 Trigonometric Functions (in Radians)

* `sin`, `cos`, `tan`
* `asin`, `acos`, `atan`
* Hyperbolic functions: `sinh`, `cosh`, `tanh`

### 🧮 Matrix Operations

* 1×2 × 2×1 multiplication
* 2×2 × 2×2 multiplication
* 2×2 × 2×1 multiplication
* 1×2 × 2×2 multiplication

---

## 🛠️ Technologies Used

* **Python 3**
* Built-in libraries:

  * `math` – for real-number mathematical functions
  * `cmath` – for complex number support

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/RandyBlessingOseiNartey/scientific_calculator.git
cd scientific-calculator
```

### 2. Run the Program

```bash
python scientific_calculator.py
```

---

## 💻 Usage

1. Run the program.
2. Enter your username when prompted.
3. Choose a mode from the main menu:

   * Arithmetic
   * Other Functions
   * Equations
   * Trigonometry
   * Matrices
4. Follow the prompts to input values and get results.

---

## 🧠 Example

```
Enter your full username: Randy
Hello, Randy!

--- Calculator Main Menu ---
a) Arithmetic operations
b) Other functions
c) Equations
d) Trigonometric functions
e) Matrices
q) Quit

Choose mode: a
Enter operator (+, -, *, /): *
Enter first number: 5
Enter second number: 4

Result: 5 * 4 = 20
```

---

## ⚠️ Error Handling

The calculator includes:

* Input validation for numbers and operators
* Domain checks (e.g., log of negative numbers)
* Division-by-zero protection
* Handling of undefined trigonometric values

---

## 📁 Project Structure

```
scientific-calculator/
│
├── calculator.py     # Main application file
└── README.md         # Project documentation
```

---

## 🔮 Future Improvements

* GUI version using Tkinter or PyQt
* Support for degrees in trigonometry
* More advanced matrix operations (determinants, inverses)
* History of calculations
* Unit testing

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

* Fork the repository
* Create a new branch
* Submit a pull request

---

## 📜 License

This project is open-source and available under the **MIT License**.

---

## 👨‍💻 Author

Developed by **Randy Blessing Osei-Nartey**

---

## 🙌 Acknowledgements

Inspired by scientific calculators and mathematical problem-solving tools used in academia.

---
