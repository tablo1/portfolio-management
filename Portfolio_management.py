import customtkinter as ctk
import yfinance as yf
import matplotlib.pyplot as plt

ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue") 

class PortfolioApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Analysis Investment Portfolio")
        self.geometry("500x350")
        self.resizable(False, False)
        
        self.added_tickers = []
        self.added_shares = []

        self.ticker_label = ctk.CTkLabel(self, text="Tickers", font=("Arial", 15, "bold"))
        self.ticker_label.place(x=50, y=30)
        
        self.ticker_entry = ctk.CTkEntry(self, placeholder_text="Example: META", width=180, height=40)
        self.ticker_entry.place(x=50, y=60)

        self.share_label = ctk.CTkLabel(self, text="Share number", font=("Arial", 15, "bold"))
        self.share_label.place(x=260, y=30)
        
        self.share_entry = ctk.CTkEntry(self, placeholder_text="Example: 10", width=180, height=40)
        self.share_entry.place(x=260, y=60)

        self.add_button = ctk.CTkButton(self, text="+", width=40, height=40, font=("Arial", 20, "bold"), command=self.add_to_list)
        self.add_button.place(x=225, y=110)

        self.list_label = ctk.CTkLabel(self, text="Added list: Blank", font=("Arial", 12, "italic") , wraplength=400)
        self.list_label.place(x=50, y=150)

        self.start_button = ctk.CTkButton(self, text="Start", font=("Arial", 16, "bold"), width=150, height=40, command=self.draw_graph)
        self.start_button.place(x=175, y=250)

    def add_to_list(self):
        ticker = self.ticker_entry.get().strip().upper()
        share_str = self.share_entry.get().strip()

        if ticker and share_str:
            try:
                share = float(share_str)
                self.added_tickers.append(ticker)
                self.added_shares.append(share)

                display_text = "Added list: " + ", ".join([f"{t}({s})" for t, s in zip(self.added_tickers, self.added_shares)])
                self.list_label.configure(text=display_text, font=("Arial", 12, "normal"))
                
                self.ticker_entry.delete(0, ctk.END)
                self.share_entry.delete(0, ctk.END)
            except ValueError:
                self.list_label.configure(text="Error: Share quantity must be a number!")
        
    def draw_graph(self):
        if not self.added_tickers:
            self.list_label.configure(text="Please enter at least one stock ticker and click (+) first!")
            return

        portfolio_values = []
        labels = []

        self.list_label.configure(text="Connecting to yfinance to fetch market data...")
        self.update()

        for ticker, share_count in zip(self.added_tickers, self.added_shares):
            try:
                stock_data = yf.Ticker(ticker)
                historical_data = stock_data.history(period="1d")
                if not historical_data.empty:
                    current_price = historical_data['Close'].iloc[0]
                    total_value = share_count * current_price
                    portfolio_values.append(total_value)
                    labels.append(f"{ticker}\n({share_count} shares)")
            except Exception:
                pass

        if portfolio_values:
           
            plt.figure(figsize=(6, 6))
            plt.pie(portfolio_values, labels=labels, autopct='%1.1f%%', startangle=140,
                    colors=['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0'])
            plt.title("Portfolio Allocation", fontsize=12, fontweight='bold')
            plt.show()
            self.list_label.configure(text="Graph drawn successfully!")
        else:
            self.list_label.configure(text="Failed to fetch data. Please check the stock ticker or your internet connection!")

if __name__ == "__main__":
    app = PortfolioApp()
    app.mainloop()