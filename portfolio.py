import webbrowser
import os

# Get the absolute path of index.html
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "index.html")

# Convert to file URL
file_url = "file://" + file_path.replace("\\", "/")

# Open in default browser
webbrowser.open_new_tab(file_url)
