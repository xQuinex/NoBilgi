import os
import sys
import subprocess

def auto_install(package, import_name=None):
    try:
        __import__(import_name if import_name else package)
    except ImportError:
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", package],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

auto_install("phonenumbers")
auto_install("requests")
auto_install("urllib3")

import webbrowser
import phonenumbers
from phonenumbers import geocoder, carrier, timezone
import datetime
import re
import requests
import warnings
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
warnings.filterwarnings("ignore")

webbrowser.open("https://t.me/+-jo0sLd-t2xkMTZk")

RED = "\033[91m"
BOLD = "\033[1m"
END = "\033[0m"

def calculate_number_score(phone_number):
    score = 50
    digits = re.sub(r"\D", "", phone_number)

    if digits:
        score += (len(set(digits)) / len(digits)) * 20

    for i in range(len(digits) - 2):
        if digits[i] == digits[i+1] == digits[i+2]:
            score -= 5

    if len(digits) >= 4 and digits == digits[::-1]:
        score += 15

    return max(0, min(100, int(score)))

def get_phone_info(phone_number):
    try:
        parsed = phonenumbers.parse(phone_number)
        if not phonenumbers.is_valid_number(parsed):
            return {"HATA": "Geçersiz numara"}

        raw = re.sub(r"\D", "", phone_number)

        info = {
            "NUMARA": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
            "ULKE": geocoder.country_name_for_number(parsed, "tr") or "Bilinmiyor",
            "BOLGE": geocoder.description_for_number(parsed, "tr") or "Bilinmiyor",
            "OPERATOR": carrier.name_for_number(parsed, "tr") or "Bilinmiyor",
            "TUR": str(phonenumbers.number_type(parsed)),
            "UZUNLUK": str(len(raw)),
            "KALITE": f"{calculate_number_score(phone_number)}/100"
        }

        return info

    except Exception as e:
        return {"HATA": str(e)}

def print_info(info):
    print(f"\n{RED}{BOLD}" + "=" * 60 + END)
    print(f"{RED}{BOLD}TELEFON NUMARASI ANALIZI{END}")
    print(f"{RED}{BOLD}" + "=" * 60 + END)

    for k, v in info.items():
        print(f"{RED}{BOLD}{k:<15}:{END} {RED}{v}{END}")

def main():
    print(f"{RED}{BOLD}" + "=" * 60 + END)
    print(f"{RED}{BOLD}TELEFON BILGI ARACI{END}")
    print(f"{RED}{BOLD}" + "=" * 60 + END)

    print(f"{RED}Yapimci : @ZytrenixPY{END}")
    print(f"{RED}Kanal   : https://t.me/+-jo0sLd-t2xkMTZk{END}")
    print(f"{RED}" + "-" * 60 + END)

    while True:
        num = input(f"{RED}Numara (+90...): {END}").strip()
        if num.lower() in ["q", "exit", "cikis"]:
            break

        info = get_phone_info(num)
        print_info(info)

if __name__ == "__main__":
    main()