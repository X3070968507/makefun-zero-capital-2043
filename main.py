import os

TEXT = """$0 to $500 in 72h: sell finished fixes.
H0-3: AI assistant builds 2 free demos (booking page, menu page) on GitHub Pages. No spend.
H3-10, Google Maps+Instagram: list 60 dentists, salons, cafes with no online booking/menu; DM/email each: "Hi [Name], patients can't book you after hours. I built your booking page free to view: [link]. $150 flat, live tomorrow, pay only when it works. Want it?" Cafes: "$100 menu+WhatsApp order page."
H10-24: Reply in 1h; confirm price/deadline in writing. Build each accepted page with the assistant in 2h: services, prices, map, tap-to-call, form to their email/WhatsApp.
H24-48: Deliver first 2 booking pages ($150x2=$300). Send Stripe payment link on delivery; transfer domain/page after payment clears same day.
H48-72: Deliver 2 cafe menu pages ($100x2=$200), same payment-on-delivery. Total $500. If a buyer stalls, message the next 20 on the list with the identical script; demos already exist, so marginal cost stays $0."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
