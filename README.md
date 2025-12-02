# Quadratic Solver Fix

This folder contains a fixed version of the C program that solves quadratic equations.

Files:
- `idk_fixed.c` — Fixed C source.
- `idk` — Original file (left unchanged).

Compile and run (PowerShell / Mingw-w64 GCC):

```powershell
# Compile
gcc -o idk_fixed "e:\my shit not open\idk_fixed.c" -lm

# Run
.\idk_fixed
```

Notes:
- If you use MSVC `cl`, compile with the Visual Studio developer command prompt.
- The fixed program handles the `a == 0` case (linear equations) and prints messages for infinite/no solutions or no real roots.
