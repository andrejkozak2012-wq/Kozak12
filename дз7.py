import tkinter as tk
from tkinter import messagebox
import requests


class CurrencyConverter:

  def __init__(self):
    self.usd_rate = self.fetch_usd_rate()

  def fetch_usd_rate(self):
    """Fetches the current USD exchange rate from the National Bank of Ukraine (NBU) API."""
    try:
      url = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?valcode=USD&json"
      response = requests.get(url)
      data = response.json()
      if data and isinstance(data, list):
        return data[0]["rate"]
    except Exception as e:
      print(f"Error fetching rate: {e}")
    # Fallback rate if network is unavailable
    return 41.50

  def convert_uah_to_usd(self, uah_amount):
    """Converts UAH to USD based on the current NBU rate."""
    if self.usd_rate <= 0:
      return 0.0
    return uah_amount / self.usd_rate


class CurrencyConverterApp:

  def __init__(self, root):
    self.root = root
    self.root.title("NBU Currency Converter")
    self.root.geometry("360x280")
    self.root.config(bg="#f4f4f4")

    self.converter = CurrencyConverter()

    # Title label
    self.title_label = tk.Label(
        root,
        text="UAH to USD Converter",
        font=("Arial", 14, "bold"),
        bg="#f4f4f4",
        fg="#333333",
    )
    self.title_label.pack(pady=15)

    # Rate display
    self.rate_label = tk.Label(
        root,
        text=f"Current USD Rate: {self.converter.usd_rate} UAH",
        font=("Arial", 10),
        bg="#f4f4f4",
        fg="#555555",
    )
    self.rate_label.pack(pady=5)

    # Entry label & input field
    self.entry_label = tk.Label(
        root, text="Enter amount in UAH:", font=("Arial", 10), bg="#f4f4f4"
    )
    self.entry_label.pack(pady=5)

    self.entry_amount = tk.Entry(root, font=("Arial", 12), justify="center")
    self.entry_amount.pack(pady=5)

    # Convert button
    self.convert_button = tk.Button(
        root,
        text="Convert",
        font=("Arial", 10, "bold"),
        bg="#4CAF50",
        fg="white",
        padx=10,
        pady=5,
        command=self.perform_conversion,
    )
    self.convert_button.pack(pady=10)

    # Result label
    self.result_label = tk.Label(
        root, text="", font=("Arial", 12, "bold"), bg="#f4f4f4", fg="#008000"
    )
    self.result_label.pack(pady=10)

  def perform_conversion(self):
    """Handles button click event, performs validation and conversion."""
    try:
      uah_text = self.entry_amount.get()
      if not uah_text:
        messagebox.showerror("Error", "Please enter an amount in UAH.")
        return

      uah_value = float(uah_text)
      if uah_value < 0:
        messagebox.showerror("Error", "Amount cannot be a negative number.")
        return

      usd_value = self.converter.convert_uah_to_usd(uah_value)
      self.result_label.config(text=f"Result: {usd_value:.2f} USD")
    except ValueError:
      messagebox.showerror("Error", "Please enter a valid numeric value.")


if __name__ == "__main__":
  root = tk.Tk()
  app = CurrencyConverterApp(root)
  root.mainloop()