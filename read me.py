def parse_line(line): 
return line.strip().split() 
def handle_function(tokens): 
if len(tokens) < 2 or tokens[0] != "FUNCTION": 
raise ValueError("Invalid FUNCTION syntax") 
function_name = tokens[1] 
return f"int {function_name}(int n) {{\n" 
def handle_if_statement(tokens): 
condition = ' '.join(tokens[1:]) 
return f"    if ({condition}) {{\n" 
def handle_else_statement(tokens): 
return "    } else {\n" 
def handle_return_statement(tokens): 
if len(tokens) < 2 or tokens[0] != "RETURN": 
raise ValueError("Invalid RETURN syntax") 
expression = ' '.join(tokens[1:]) 
return f"    return {expression};\n" 
def handle_end_statement(tokens): 
if len(tokens) < 2 or tokens[0] != "END" or tokens[1] != "FUNCTION": 
raise ValueError("Invalid END FUNCTION syntax") 
return "}\n" 
def convert_pseudocode_to_c(pseudocode): 
lines = pseudocode.strip().split('\n') 
ccode = "#include <stdio.h>\n\n" 
for line in lines: 
tokens = parse_line(line) 
if not tokens: 
continue 
command = tokens[0] 
if command == "FUNCTION": 
ccode += handle_function(tokens) 
elif command == "IF": 
ccode += handle_if_statement(tokens) 
elif command == "ELSE": 
ccode += handle_else_statement(tokens) 
elif command == "RETURN": 
ccode += handle_return_statement(tokens) 
elif command == "END": 
ccode += handle_end_statement(tokens) 
elif command == "ENDIF": 
continue  # Ignore ENDIF command 
else: 
raise ValueError(f"Unknown command: {command}") 
return ccode 
# Complex Pseudocode 
complex_pseudocode = """ 
FUNCTION factorial(n) 
IF n <= 1 THEN 
RETURN 1 
ELSE 
RETURN n * factorial(n - 1) 
ENDIF 
END FUNCTION 
""" 
print("Complex Pseudocode:\n", complex_pseudocode) 
# Convert pseudocode to C code 
try: 
ccode = convert_pseudocode_to_c(complex_pseudocode) 
print("\nThe corresponding C code for the given pseudocode is:\n", ccode) 
except ValueError as e: 
print(f"Error: {e}")
