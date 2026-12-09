import csv
import time
import requests

API_KEY = "8dbd4de63b3cb0f1066665819adc8096641172bd"

emails = [
    "monikachatgpt24@gmail.com",
    "not-an-email",
    "test@thisdomaindoesnotexist12345.com",
]

def check(email):
    if "@" not in email or "." not in email:
        return "invalid", "not an email"
    url = "https://api.hunter.io/v2/email-verifier"
    info = {"email": email, "api_key": API_KEY}

    try:
        response = requests.get(url, params=info, timeout=60)
    except Exception as error:
        return "unknown", "could not reach Hunter: " + str(error)

    if response.status_code != 200:
        return "unknown", "Hunter gave error code " + str(response.status_code)

    status = response.json()["data"]["status"]

    if status == "valid":
        return "exists", "the mail server accepted this address"
    if status == "invalid":
        return "does not exist", "the mail server rejected this address"
    if status == "accept_all":
        return "unknown", "domain accepts every address, cannot tell"
    return "unknown", "Hunter says: " + status


results = []

for email in emails:
    answer, reason = check(email)
    print(email, "->", answer, "-", reason)
    results.append([email, answer, reason])
    time.sleep(1)

with open("results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["email", "answer", "reason"])
    writer.writerows(results)

print("\nSaved to results.csv")