import pandas as pd
import streamlit as st

# Set page title and icon
st.set_page_config(page_title="Electro", page_icon="⚡")

# Main Headers
st.title("Hello World")
st.write("Hello Welcome To My First Webpage!")

# Ordered and Unordered List Explanations
st.header("The meaning of OL (Ordered) and UL (Unordered) lists")
st.write("Look at the examples below to understand it. This is simple.")

st.subheader("OL Example")
st.markdown("1. Use numbers\n2. Listed")

st.subheader("UL Example")
st.markdown("* Use dots\n* Listed")

st.markdown("---")

# Table section
st.header("HTML Elements and Actions")
st.write("A void element is an element that does not have a closing tag.")

# Table Data
data = {
    "Code in HTML": ["<h1>", "<h2>", "<p>", "<strong>", "<br>", "<img>"],
    "Action": [
        "Usually big, explains topic",
        "Medium subheading",
        "Used to write a paragraph",
        "Makes text bold",
        "Makes a line break",
        "Displays an image",
    ],
    "Void or Not": [
        "Not Void",
        "Not Void",
        "Not Void",
        "Not Void",
        "Void",
        "Void",
    ],
}

df = pd.DataFrame(data)
st.table(df)

st.markdown("---")

# Links
st.write("Go to [Codepen](https://codepen.io) to start coding!")


import tkinter as tk
from tkinter import ttk

# Initialize the main window
root = tk.Tk()
root.title("Electro")
root.geometry("600x600")
root.configure(bg="black")

# Hello World Title
title = tk.Label(
    root, text="Hello World", fg="red", bg="black", font=("Arial", 24, "bold")
)
title.pack(pady=10)

# Welcome Subtitle
subtitle = tk.Label(
    root,
    text="Hello Welcome To My First Webpage!",
    fg="#9000ff",
    bg="black",
    font=("Arial", 14),
)
subtitle.pack(pady=5)

# List Explanation
info_text = tk.Label(
    root,
    text="ol = Ordered List (Numbers)\nul = Unordered List (Dots)",
    fg="orange",
    bg="black",
    font=("Arial", 12),
)
info_text.pack(pady=15)

# Separator Line
separator = tk.Frame(root, height=2, bd=1, relief="sunken", bg="white")
separator.pack(fill="x", padx=20, pady=10)

# Table Title
table_title = tk.Label(
    root,
    text="HTML Codes & Actions",
    fg="cyan",
    bg="black",
    font=("Arial", 16),
)
table_title.pack(pady=5)

# Designing the Table Frame
table_frame = tk.Frame(root)
table_frame.pack(pady=10)

# Creating the Table columns
columns = ("code", "action", "void")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=5)

# Define Headings
tree.heading("code", text="Code in HTML")
tree.heading("action", text="Action")
tree.heading("void", text="Void or Not")

# Table Rows Data
html_data = [
    ("<h1>", "Big topic title", "Not Void"),
    ("<h2>", "Medium subheading", "Not Void"),
    ("<p>", "Paragraph text", "Not Void"),
    ("<br>", "Line break", "Void"),
    ("<img>", "Image display", "Void"),
]

# Insert Data into Table
for row in html_data:
    tree.insert("", tk.END, values=row)

tree.pack()

# Footer Link Text
footer = tk.Label(
    root,
    text="Go to CodePen or download VS Code",
    fg="yellow",
    bg="black",
    font=("Arial", 11, "underline"),
)
footer.pack(pady=20)

# Keep the window running
root.mainloop()
