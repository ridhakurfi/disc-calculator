#1

# price = 100000
# discount = 20
# money = 500

# print(price)
# print(discount)
# print(money)

#2

# price = 100000
# discount = 20

# final_price = price * (1 - discount / 100)

# print(final_price)

#3

# def say_hello():
#     print("Hello, student!")
#     print("Good Morning")
# say_hello()

#4

import tkinter as tk

root = tk.Tk()
root.title("Desktop Calculator Application")
root.geometry("400x500")

price_label = tk.Label(root, text="Original Price:")
price_label.pack()

price_entry = tk.Entry(root)
price_entry.pack()

discount_label = tk.Label(root, text="Discount (%):")
discount_label.pack()

discount_entry = tk.Entry(root)
discount_entry.pack()

result_label = tk.Label(root, text="Final Price: Rp. 0.00")
result_label.pack(pady=10)

def calculate_discount():
    price = float(price_entry.get())
    discount = float(discount_entry.get())

    final_price = price * (1 - discount / 100)

    result_label.config(
        text=f"Final Price: Rp. {final_price:,.2f}"
    )

calculate_button = tk.Button(
    root,
    text="Calculate",
    command=calculate_discount
)
calculate_button.pack()

root.mainloop()