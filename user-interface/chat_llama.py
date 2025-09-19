import tkinter as tk
from tkinter import scrolledtext
from huggingface_hub import InferenceClient

# Replace with your actual Hugging Face API token
HF_API_TOKEN = "YOUR TOKEN HERE"

# Initialize the Hugging Face API client
client = InferenceClient(token=HF_API_TOKEN)

# Function to get response from LLaMA model
def get_response(user_input):
    completion = client.chat_completion(
        model="meta-llama/Llama-3.1-8B-Instruct",
        messages=[{"role": "user", "content": user_input}],
    )
    return completion.choices[0].message.content

# Function to handle sending a message
def send_message(event=None):  # event arg lets us bind Enter key
    user_input = entry.get()
    if user_input.strip():
        # Display user message
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END, f"You: {user_input}\n\n")
        chat_area.yview(tk.END)
        chat_area.config(state=tk.DISABLED)

        # Get model response
        model_response = get_response(user_input)

        # Display model response
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END, f"LLaMA: {model_response}\n\n")
        chat_area.yview(tk.END)
        chat_area.config(state=tk.DISABLED)

        entry.delete(0, tk.END)

# Create the main window
root = tk.Tk()
root.title("🤖 Chat with LLaMA")
root.geometry("600x500")
root.minsize(500, 400)

# Chat area
chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=60,
    height=20,
    state=tk.DISABLED,
    font=("Segoe UI", 11),
    bg="#f9f9f9"
)
chat_area.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

# Entry box
entry = tk.Entry(root, width=50, font=("Segoe UI", 11))
entry.grid(row=1, column=0, padx=10, pady=10, sticky="ew")

# Bind Enter key to send
entry.bind("<Return>", send_message)

# Send button
send_button = tk.Button(
    root,
    text="Send",
    command=send_message,
    bg="#4CAF50",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    padx=15,
    pady=5
)
send_button.grid(row=1, column=1, padx=10, pady=10)

# Make rows/cols resize properly
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)

# Start GUI loop
root.mainloop()
