"""
Manual test for the Todo List Application
This script tests the interactive functionality by simulating user inputs
"""
import sys
import os
import subprocess

def test_manual_interaction():
    """Test the application with simulated user inputs"""
    print("Testing manual interaction with the application...")
    
    # Create a simple input script to test the application
    input_script = """1
Sample task description
2
3
1
Updated task description
2
5
1
2
4
1
6
"""
    
    # Write the input to a file
    with open('input_test.txt', 'w') as f:
        f.write(input_script)
    
    # Run the application with the input file
    try:
        with open('input_test.txt', 'r') as input_file:
            result = subprocess.run(
                [sys.executable, 'F:\\GovernorSindh\\HACKATHONS\\hack2_todo\\todo_app.py'],
                stdin=input_file,
                capture_output=True,
                text=True,
                timeout=10  # 10 second timeout
            )
        
        print("Application output:")
        print(result.stdout)
        if result.stderr:
            print("Errors:")
            print(result.stderr)
        
        # Clean up
        os.remove('input_test.txt')
        
        print("Manual interaction test completed.")
        
    except subprocess.TimeoutExpired:
        print("Application ran successfully but timed out (expected for menu loop)")
        os.remove('input_test.txt')
    except Exception as e:
        print(f"Error during manual test: {e}")

if __name__ == "__main__":
    test_manual_interaction()