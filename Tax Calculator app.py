import tkinter as tk

class TaxCalculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title('Tax Calculator')
        self.window.geometry('400x250')
        self.window.resizable(False, False)

        # Salary input
        tk.Label(self.window, text='Monthly Salary:').grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.salary_field = tk.Entry(self.window)
        self.salary_field.grid(row=0, column=1, padx=10, pady=10)

        # Tax percentage input
        tk.Label(self.window, text='Tax Percentage (%):').grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.tax_field = tk.Entry(self.window)
        self.tax_field.grid(row=1, column=1, padx=10, pady=10)

        # Result label
        self.result_label = tk.Label(self.window, text='Tax will be shown here.')
        self.result_label.grid(row=3, column=0, columnspan=2, pady=20)

        # Calculate button
        calculate_btn = tk.Button(self.window, text='Calculate Tax', command=self.calculate_tax)
        calculate_btn.grid(row=2, column=1, pady=10)

    def calculate_tax(self):
        try:
            salary = float(self.salary_field.get())
            tax_percent = float(self.tax_field.get())
            tax_amount = (salary * tax_percent) / 100
            self.result_label.config(text=f"Tax: {tax_amount:.2f}")
        except ValueError:
            self.result_label.config(text="Please enter valid numbers.")

    def run(self):
        self.window.mainloop()

# Run the app
if __name__ == '__main__':
    app = TaxCalculator()
    app.run()
