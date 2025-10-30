import requests
from bs4 import BeautifulSoup
import pandas as pd
import tkinter as tk
from tkinter import messagebox, ttk
import threading

def scrape_data():
    base_url = "https://books.toscrape.com/catalogue/page-{}.html"
    products = []

    total_pages = 50
    progress_bar["maximum"] = total_pages

    status_label.config(text="Scraping data... Please wait.")
    window.update_idletasks()

    for page in range(1, total_pages + 1):
        url = base_url.format(page)
        response = requests.get(url)

        if response.status_code != 200:
            break

        soup = BeautifulSoup(response.text, "html.parser")

        for product in soup.find_all("article", class_="product_pod"):
            title = product.h3.a["title"]
            price = product.find("p", class_="price_color").text.strip()
            rating = product.find("p", class_="star-rating")["class"][1]
            products.append([title, price, rating])

        progress_bar["value"] = page
        progress_label.config(text=f"Progress: {page}/{total_pages} pages")
        window.update_idletasks()

    df = pd.DataFrame(products, columns=["Product Name", "Price", "Rating"])
    df.to_csv("data/products.csv", index=False)

    status_label.config(text="✅ Scraping Completed! Saved as products.csv")
    messagebox.showinfo("Done", "Scraping completed successfully!")

def start_scraping_thread():
    thread = threading.Thread(target=scrape_data)
    thread.start()

window = tk.Tk()
window.title("📘 Book Store Web Scraper")
window.geometry("450x300")  # <-- Increased Size

title_label = tk.Label(window, text="Books Web Scraper Tool", font=("Arial", 16, "bold"))
title_label.pack(pady=15)

scrape_button = tk.Button(window, text="Start Scraping", font=("Arial", 14),
                          command=start_scraping_thread, bg="#4da6ff", fg="black")
scrape_button.pack(pady=10)

progress_bar = ttk.Progressbar(window, orient="horizontal", mode="determinate", length=300)
progress_bar.pack(pady=10)

progress_label = tk.Label(window, text="Progress: 0/50 pages", font=("Arial", 10))
progress_label.pack()

status_label = tk.Label(window, text="Status: Waiting...", font=("Arial", 12))
status_label.pack(pady=15)

window.mainloop()
