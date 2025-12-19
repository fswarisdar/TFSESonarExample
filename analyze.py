import subprocess
import sys
import glob

def run_radon():
    print("Running Radon Cyclomatic Complexity Analysis:")
    try:
        result = subprocess.run([sys.executable, "-m", "radon", "cc", "lib/", "-a"], capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
    except Exception as e:
        print(f"Error running radon: {e}")

def run_mccabe():
    print("\nRunning McCabe Complexity Analysis:")
    try:
        files = glob.glob("lib/*.py")
        if files:
            result = subprocess.run([sys.executable, "-m", "mccabe"] + files, capture_output=True, text=True)
            print(result.stdout)
            if result.stderr:
                print("Errors:", result.stderr)
        else:
            print("No Python files found in lib/")
    except Exception as e:
        print(f"Error running mccabe: {e}")

def run_pylint():
    print("\nRunning Pylint Analysis:")
    try:
        result = subprocess.run([sys.executable, "-m", "pylint", "lib/"], capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
    except Exception as e:
        print(f"Error running pylint: {e}")

if __name__ == "__main__":
    run_radon()
    run_mccabe()
    run_pylint()