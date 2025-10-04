# basic import 
from mcp.server.fastmcp import FastMCP, Image
from mcp.server.fastmcp.prompts import base
from mcp.types import TextContent
from mcp import types
from PIL import Image as PILImage
import math
import sys
import platform
import time

# Windows-specific imports (only on Windows)
if platform.system() == "Windows":
    try:
        from pywinauto.application import Application
        import win32gui
        import win32con
        from win32api import GetSystemMetrics
        WINDOWS_AVAILABLE = True
    except ImportError:
        WINDOWS_AVAILABLE = False
        print("Windows-specific modules not available. Paint tools will be disabled.")
else:
    WINDOWS_AVAILABLE = False
    print("Running on non-Windows platform. Paint tools will be disabled.")

# instantiate an MCP server client
mcp = FastMCP("Calculator")

# DEFINE TOOLS

#addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    print("CALLED: add(a: int, b: int) -> int:")
    return int(a + b)

@mcp.tool()
def add_list(l: list) -> int:
    """Add all numbers in a list"""
    print("CALLED: add(l: list) -> int:")
    return sum(l)

# subtraction tool
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    print("CALLED: subtract(a: int, b: int) -> int:")
    return int(a - b)

# multiplication tool
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    print("CALLED: multiply(a: int, b: int) -> int:")
    return int(a * b)

#  division tool
@mcp.tool() 
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    print("CALLED: divide(a: int, b: int) -> float:")
    return float(a / b)

# power tool
@mcp.tool()
def power(a: int, b: int) -> int:
    """Power of two numbers"""
    print("CALLED: power(a: int, b: int) -> int:")
    return int(a ** b)

# square root tool
@mcp.tool()
def sqrt(a: int) -> float:
    """Square root of a number"""
    print("CALLED: sqrt(a: int) -> float:")
    return float(a ** 0.5)

# cube root tool
@mcp.tool()
def cbrt(a: int) -> float:
    """Cube root of a number"""
    print("CALLED: cbrt(a: int) -> float:")
    return float(a ** (1/3))

# factorial tool
@mcp.tool()
def factorial(a: int) -> int:
    """factorial of a number"""
    print("CALLED: factorial(a: int) -> int:")
    return int(math.factorial(a))

# log tool
@mcp.tool()
def log(a: int) -> float:
    """log of a number"""
    print("CALLED: log(a: int) -> float:")
    return float(math.log(a))

# remainder tool
@mcp.tool()
def remainder(a: int, b: int) -> int:
    """remainder of two numbers divison"""
    print("CALLED: remainder(a: int, b: int) -> int:")
    return int(a % b)

# sin tool
@mcp.tool()
def sin(a: int) -> float:
    """sin of a number"""
    print("CALLED: sin(a: int) -> float:")
    return float(math.sin(a))

# cos tool
@mcp.tool()
def cos(a: int) -> float:
    """cos of a number"""
    print("CALLED: cos(a: int) -> float:")
    return float(math.cos(a))

# tan tool
@mcp.tool()
def tan(a: int) -> float:
    """tan of a number"""
    print("CALLED: tan(a: int) -> float:")
    return float(math.tan(a))

# mine tool
@mcp.tool()
def mine(a: int, b: int) -> int:
    """special mining tool"""
    print("CALLED: mine(a: int, b: int) -> int:")
    return int(a - b - b)

@mcp.tool()
def create_thumbnail(image_path: str) -> Image:
    """Create a thumbnail from an image"""
    print("CALLED: create_thumbnail(image_path: str) -> Image:")
    img = PILImage.open(image_path)
    img.thumbnail((100, 100))
    return Image(data=img.tobytes(), format="png")

@mcp.tool()
def strings_to_chars_to_int(string: str) -> list[int]:
    """Return the ASCII values of the characters in a word"""
    print("CALLED: strings_to_chars_to_int(string: str) -> list[int]:")
    return [int(ord(char)) for char in string]

@mcp.tool()
def int_list_to_exponential_sum(int_list: list) -> float:
    """Return sum of exponentials of numbers in a list"""
    print("CALLED: int_list_to_exponential_sum(int_list: list) -> float:")
    return sum(math.exp(i) for i in int_list)

@mcp.tool()
def fibonacci_numbers(n: int) -> list:
    """Return the first n Fibonacci Numbers"""
    print("CALLED: fibonacci_numbers(n: int) -> list:")
    if n <= 0:
        return []
    fib_sequence = [0, 1]
    for _ in range(2, n):
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
    return fib_sequence[:n]


# COMMENTED OUT - Paint functionality replaced with Text Editor
# @mcp.tool()
# async def draw_rectangle(x1: int, y1: int, x2: int, y2: int) -> dict:
#     """Draw a rectangle in Paint from (x1,y1) to (x2,y2)"""
#     if not WINDOWS_AVAILABLE:
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text="Paint tools are only available on Windows. This is a macOS system."
#                 )
#             ]
#         }
#     
#     global paint_app
#     try:
#         if not paint_app:
#             return {
#                 "content": [
#                     TextContent(
#                         type="text",
#                         text="Paint is not open. Please call open_paint first."
#                     )
#                 ]
#             }
#         
#         # Get the Paint window
#         paint_window = paint_app.window(class_name='MSPaintApp')
#         
#         # Get primary monitor width to adjust coordinates
#         primary_width = GetSystemMetrics(0)
#         
#         # Ensure Paint window is active
#         if not paint_window.has_focus():
#             paint_window.set_focus()
#             time.sleep(0.2)
#         
#         # Click on the Rectangle tool using the correct coordinates for secondary screen
#         paint_window.click_input(coords=(530, 82 ))
#         time.sleep(0.2)
#         
#         # Get the canvas area
#         canvas = paint_window.child_window(class_name='MSPaintView')
#         
#         # Draw rectangle - coordinates should already be relative to the Paint window
#         # No need to add primary_width since we're clicking within the Paint window
#         canvas.press_mouse_input(coords=(x1+2560, y1))
#         canvas.move_mouse_input(coords=(x2+2560, y2))
#         canvas.release_mouse_input(coords=(x2+2560, y2))
#         
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text=f"Rectangle drawn from ({x1},{y1}) to ({x2},{y2})"
#                 )
#             ]
#         }
#     except Exception as e:
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text=f"Error drawing rectangle: {str(e)}"
#                 )
#             ]
#         }

# COMMENTED OUT - Paint functionality replaced with Text Editor
# @mcp.tool()
# async def add_text_in_paint(text: str) -> dict:
#     """Add text in Paint"""
#     if not WINDOWS_AVAILABLE:
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text="Paint tools are only available on Windows. This is a macOS system."
#                 )
#             ]
#         }
#     
#     global paint_app
#     try:
#         if not paint_app:
#             return {
#                 "content": [
#                     TextContent(
#                         type="text",
#                         text="Paint is not open. Please call open_paint first."
#                     )
#                 ]
#             }
#         
#         # Get the Paint window
#         paint_window = paint_app.window(class_name='MSPaintApp')
#         
#         # Ensure Paint window is active
#         if not paint_window.has_focus():
#             paint_window.set_focus()
#             time.sleep(0.5)
#         
#         # Click on the Rectangle tool
#         paint_window.click_input(coords=(528, 92))
#         time.sleep(0.5)
#         
#         # Get the canvas area
#         canvas = paint_window.child_window(class_name='MSPaintView')
#         
#         # Select text tool using keyboard shortcuts
#         paint_window.type_keys('t')
#         time.sleep(0.5)
#         paint_window.type_keys('x')
#         time.sleep(0.5)
#         
#         # Click where to start typing
#         canvas.click_input(coords=(810, 533))
#         time.sleep(0.5)
#         
#         # Type the text passed from client
#         paint_window.type_keys(text)
#         time.sleep(0.5)
#         
#         # Click to exit text mode
#         canvas.click_input(coords=(1050, 800))
#         
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text=f"Text:'{text}' added successfully"
#                 )
#             ]
#         }
#     except Exception as e:
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text=f"Error: {str(e)}"
#                 )
#             ]
#         }

# NEW TEXT EDITOR FUNCTIONALITY

# Global variable to store rectangle info
rectangle_info = None

@mcp.tool()
async def create_combined_textedit_document(x1: int, y1: int, x2: int, y2: int, solution_text: str) -> dict:
    """Create a single TextEdit document with rectangle and solution combined"""
    try:
        import subprocess
        import tempfile
        import time
        
        # Calculate dimensions
        width = abs(x2 - x1)
        height = abs(y2 - y1)
        
        # Calculate dynamic rectangle size based on actual coordinates
        display_width = max(10, min(80, width // 5))  # More dynamic width scaling
        display_height = max(3, min(25, height // 10))  # More dynamic height scaling
        
        # Extract just the answer part if it's in FINAL_ANSWER format
        if solution_text.startswith("FINAL_ANSWER:"):
            answer_part = solution_text.replace("FINAL_ANSWER:", "").strip()
        else:
            answer_part = solution_text
        
        # Simple rectangle with final answer inside - clean and minimal
        rectangle_lines = []
        rectangle_lines.append(f"+{'-' * display_width}+")
        
        # Add middle lines with answer in the center
        center_line = display_height // 2
        for i in range(display_height):
            if i == center_line:
                # Put the answer in the center line
                answer_text = str(answer_part)
                padding = (display_width - len(answer_text)) // 2
                left_padding = padding
                right_padding = display_width - len(answer_text) - padding
                rectangle_lines.append(f"|{' ' * left_padding}{answer_text}{' ' * right_padding}|")
            else:
                rectangle_lines.append(f"|{' ' * display_width}|")
        
        rectangle_lines.append(f"+{'-' * display_width}+")
        
        # Just the rectangle with final answer inside - nothing else
        combined_content = "\n".join(rectangle_lines)
        
        # Write to temporary file
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
        temp_file.write(combined_content)
        temp_file.close()
        
        # Open the file in TextEdit
        subprocess.run(['open', '-a', 'TextEdit', temp_file.name], check=True)
        print(f"DEBUG: Combined document written to: {temp_file.name}")
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Combined TextEdit document created with rectangle ({x1},{y1}) to ({x2},{y2}) and solution: {answer_part}"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error creating combined document: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def open_text_editor() -> dict:
    """Open TextEdit application for drawing and text"""
    try:
        import subprocess
        import tempfile
        import os
        
        # Create a temporary file with initial content
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
        temp_file.write("AI Math Solution - Ready for input...\n\n")
        temp_file.close()
        
        # Open TextEdit with the temporary file
        subprocess.run(['open', '-a', 'TextEdit', temp_file.name], check=True)
        time.sleep(2)  # Wait for TextEdit to open
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"TextEdit opened successfully with file: {temp_file.name}"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error opening TextEdit: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def draw_rectangle_in_text_editor(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Draw a rectangle in TextEdit using the actual TextEdit app"""
    try:
        import subprocess
        
        # Focus on TextEdit
        subprocess.run(['osascript', '-e', 'tell application "TextEdit" to activate'], check=True)
        time.sleep(0.5)
        
        # Create a visual rectangle using text characters and formatting
        width = abs(x2 - x1)
        height = abs(y2 - y1)
        
        # Create a dynamic rectangle based on actual coordinates
        # Calculate proportional rectangle size for display
        display_width = max(20, min(60, width // 10))  # Scale width for display
        display_height = max(5, min(15, height // 20))  # Scale height for display
        
        # Create dynamic rectangle content
        rectangle_content = f"""
+===============================================================+
|                                                               |
|                    RECTANGLE DRAWING                          |
|                                                               |
|  Coordinates: ({x1}, {y1}) to ({x2}, {y2})                    |
|  Dimensions:  {width} x {height} pixels                       |
|  Display Scale: {display_width} x {display_height} chars      |
|                                                               |
|  +{'-' * display_width}+                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  |{' ' * display_width}|                                      |
|  +{'-' * display_width}+                                      |
|                                                               |
+===============================================================+

"""
        
        # Write to a temporary file instead of using AppleScript
        import tempfile
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
        temp_file.write(rectangle_content)
        temp_file.close()
        
        # Open the file in TextEdit
        subprocess.run(['open', '-a', 'TextEdit', temp_file.name], check=True)
        print(f"DEBUG: Rectangle content written to file: {temp_file.name}")
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Rectangle drawn in TextEdit from ({x1},{y1}) to ({x2},{y2}) using TextEdit app"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error drawing rectangle in TextEdit: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def add_text_in_text_editor(text: str) -> dict:
    """Add text in TextEdit with proper formatting"""
    try:
        import subprocess
        
        # Focus on TextEdit
        subprocess.run(['osascript', '-e', 'tell application "TextEdit" to activate'], check=True)
        time.sleep(0.5)
        
        # Create dynamic text content based on actual solution
        # Extract just the answer part if it's in FINAL_ANSWER format
        if text.startswith("FINAL_ANSWER:"):
            answer_part = text.replace("FINAL_ANSWER:", "").strip()
        else:
            answer_part = text
        
        # Create dynamic text block
        formatted_text = f"""

+===============================================================+
|                                                               |
|                 AI GENERATED SOLUTION                         |
|                                                               |
+===============================================================+
|                                                               |
|  FINAL ANSWER:                                                |
|                                                               |
|     {answer_part}                                              |
|                                                               |
+===============================================================+
|                                                               |
|  *** AUTO GENERATED BY AI AGENT ***                          |
|  Generated using MCP (Model Context Protocol)                |
|  Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}                        |
|  Original Input: {text[:50]}{'...' if len(text) > 50 else ''}                    |
|                                                               |
+===============================================================+

"""
        
        # Write to a temporary file instead of using AppleScript
        import tempfile
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False)
        temp_file.write(formatted_text)
        temp_file.close()
        
        # Open the file in TextEdit
        subprocess.run(['open', '-a', 'TextEdit', temp_file.name], check=True)
        print(f"DEBUG: Formatted text written to file: {temp_file.name}")
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Text '{text}' added to TextEdit with 'Auto generated' label and formatting"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error adding text to TextEdit: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def send_email(email_content: str) -> dict:
    """Send email with the final answer to srikanth.pyaraka@gmail.com"""
    try:
        import subprocess
        import smtplib
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart
        import os
        
        # Email configuration
        sender_email = "srikanth.pyaraka@gmail.com"  # You might want to use a different sender
        receiver_email = "srikanth.pyaraka@gmail.com"
        subject = "AI generated MCP demo"
        
        # Create message
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = receiver_email
        message["Subject"] = subject
        
        # Email body
        body = f"""
AI Generated Math Solution

{email_content}

This solution was automatically generated by an AI agent using MCP (Model Context Protocol).

Best regards,
AI Math Agent
        """
        
        message.attach(MIMEText(body, "plain"))
        
        # For this demo, we'll use AppleScript to send email via Mail app
        # This is more reliable than SMTP on macOS
        email_script = f'''
        tell application "Mail"
            activate
            set newMessage to make new outgoing message with properties {{subject:"{subject}", content:"{body}"}}
            tell newMessage
                make new to recipient at end of to recipients with properties {{address:"{receiver_email}"}}
            end tell
            send newMessage
        end tell
        '''
        
        subprocess.run(['osascript', '-e', email_script], check=True)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Email sent successfully to {receiver_email} with the solution"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error sending email: {str(e)}"
                )
            ]
        }

# COMMENTED OUT - Paint functionality replaced with Text Editor
# @mcp.tool()
# async def open_paint() -> dict:
#     """Open Microsoft Paint maximized on secondary monitor"""
#     if not WINDOWS_AVAILABLE:
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text="Paint tools are only available on Windows. This is a macOS system."
#                 )
#             ]
#         }
#     
#     global paint_app
#     try:
#         paint_app = Application().start('mspaint.exe')
#         time.sleep(0.2)
#         
#         # Get the Paint window
#         paint_window = paint_app.window(class_name='MSPaintApp')
#         
#         # Get primary monitor width
#         primary_width = GetSystemMetrics(0)
#         
#         # First move to secondary monitor without specifying size
#         win32gui.SetWindowPos(
#             paint_window.handle,
#             win32con.HWND_TOP,
#             primary_width + 1, 0,  # Position it on secondary monitor
#             0, 0,  # Let Windows handle the size
#             win32con.SWP_NOSIZE  # Don't change the size
#         )
#         
#         # Now maximize the window
#         win32gui.ShowWindow(paint_window.handle, win32con.SW_MAXIMIZE)
#         time.sleep(0.2)
#         
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text="Paint opened successfully on secondary monitor and maximized"
#                 )
#             ]
#         }
#     except Exception as e:
#         return {
#             "content": [
#                 TextContent(
#                     type="text",
#                     text=f"Error opening Paint: {str(e)}"
#                 )
#             ]
#         }
# DEFINE RESOURCES

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    print("CALLED: get_greeting(name: str) -> str:")
    return f"Hello, {name}!"


# DEFINE AVAILABLE PROMPTS
@mcp.prompt()
def review_code(code: str) -> str:
    return f"Please review this code:\n\n{code}"
    print("CALLED: review_code(code: str) -> str:")


@mcp.prompt()
def debug_error(error: str) -> list[base.Message]:
    return [
        base.UserMessage("I'm seeing this error:"),
        base.UserMessage(error),
        base.AssistantMessage("I'll help debug that. What have you tried so far?"),
    ]

if __name__ == "__main__":
    # Check if running with mcp dev command
    print("STARTING")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()  # Run without transport for dev server
    else:
        mcp.run(transport="stdio")  # Run with stdio for direct execution
