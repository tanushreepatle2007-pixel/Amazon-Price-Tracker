from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv
from email.message import EmailMessage

load_dotenv()

SMTP_ADDRESS = os.getenv("SMTP_ADDRESS")
EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

url = "https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6"

# header = {
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
#     "Accept-Encoding": "gzip, deflate, br, zstd",
#     "Accept-Language": "en-GB,de;q=0.8,fr;q=0.6,en;q=0.4,ja;q=0.2",
#     "Dnt": "1",
#     "Priority": "u=1",
#     "Sec-Fetch-Dest": "document",
#     "Sec-Fetch-Mode": "navigate",
#     "Sec-Fetch-Site": "none",
#     "Sec-Fetch-User": "?1",
#     "Sec-Gpc": "1",
#     "Upgrade-Insecure-Requests": "1",
#     "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:126.0) Gecko/20100101 Firefox/126.0",
# }

header = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.125 Safari/537.36",
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8"
}

response = requests.get(url, headers=header)
soup = BeautifulSoup(response.content, "html.parser")
print(soup.get_text(" ", strip=True)[:2000])

price_element = soup.find(
    "span",
    class_="a-price"
)

if price_element:
    price_text = price_element.find(
        "span",
        class_="a-offscreen"
    )

    if price_text:
        price = price_text.get_text(strip=True)
        print("Price:", price)
        price_as_float = float(price.replace("INR", "").replace(",", "").strip())
        print(price_as_float)
    else:
        print("Price not available")

else:
    print("Product price not found")

title = soup.find(id="productTitle").get_text().strip()
print(title)

BUY_PRICE = 10000

print("Checking price condition...")

if price_as_float < BUY_PRICE:

    print("Price is below target price!")
    print("Trying to send email...")

    message = f"{title} is on sale for {price}!\n\nBuy here: {url}"

    with smtplib.SMTP(SMTP_ADDRESS, port=587) as connection:
        connection.starttls()

        print("Connecting to Gmail...")

        connection.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        print("Login successful!")

        email = EmailMessage()
        email["Subject"] = "Amazon Price Alert!"
        email["From"] = EMAIL_ADDRESS
        email["To"] = EMAIL_ADDRESS

        email.set_content(message)

        connection.send_message(email)

        print("Email sent successfully!")

else:
    print("Price is above target price.")