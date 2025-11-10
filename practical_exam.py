# -*- coding: utf-8 -*-
"""
Author: Kennedy Iyundhu
Practical Programming Exam - Python
Date: November 2025

This script demonstrates a wide range of Python concepts including:
- Object-Oriented Programming (OOP)
- Functional programming tools (map, filter, reduce)
- Modules and imports
- File handling
- Concurrency: Multithreading and Multiprocessing
- Asynchronous programming with async/await

Each section corresponds to a different question in the exam.
"""

# ============================================================
# QUESTION 1: Classes, Review, and Refactoring
# ============================================================

class Account:
    """Represents a simple bank account model."""
    def __init__(self, initial_balance=0):
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance


# Demonstration
acc1 = Account()
acc2 = Account(150)

acc1.deposit(300)
acc1.withdraw(50)

acc2.deposit(100)
acc2.withdraw(200)

print("Account 1 Balance:", acc1.get_balance())
print("Account 2 Balance:", acc2.get_balance())


# ============================================================
# QUESTION 1b: Student Class and Average Calculation
# ============================================================

class Learner:
    """Stores student name and marks, with display functionality."""
    def __init__(self, full_name, score):
        self.full_name = full_name
        self.score = score

    def show(self):
        print(f"{self.full_name} scored {self.score}")

def compute_average(students):
    """Returns the mean score for all students."""
    total = sum(s.score for s in students)
    return total / len(students)


students = [Learner("Alice", 82), Learner("Brian", 91), Learner("Clara", 76)]
for s in students:
    s.show()
print("Class Average:", round(compute_average(students), 2))


# ============================================================
# QUESTION 2: String Utilities & Modularization
# ============================================================

def count_vowels(text):
    """Counts vowels in a given string."""
    return sum(ch.lower() in 'aeiou' for ch in text)

def check_palindrome(text):
    """Determines if the text reads the same backward."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


# Demonstration
phrase = input("\nEnter any phrase: ")
print("Vowel Count:", count_vowels(phrase))
print("Is Palindrome?:", check_palindrome(phrase))


# ============================================================
# QUESTION 2b: Mathematical Utility Functions
# ============================================================

def factorial(n):
    """Recursive factorial implementation."""
    return 1 if n <= 1 else n * factorial(n - 1)

def gcd(x, y):
    """Computes the Greatest Common Divisor (GCD) recursively."""
    return x if y == 0 else gcd(y, x % y)

def fibonacci(n):
    """Recursive Fibonacci number computation."""
    return n if n <= 1 else fibonacci(n - 1) + fibonacci(n - 2)


# ============================================================
# QUESTION 3: Functional Programming Tools (map, filter, reduce)
# ============================================================

from functools import reduce

nums = [3, 6, 9, 12, 15, 18, 21]

# Square each number
squares = list(map(lambda x: x ** 2, nums))

# Filter values greater than 100
big_squares = list(filter(lambda x: x > 100, squares))

# Sum the filtered values
summed = reduce(lambda a, b: a + b, big_squares)

print("\nFunctional Programming Results:")
print("Numbers:", nums)
print("Squares:", squares)
print("Squares > 100:", big_squares)
print("Sum of Filtered Values:", summed)


# ============================================================
# QUESTION 4: Functional Programming with Real Data
# ============================================================

import csv
import requests

url = "https://raw.githubusercontent.com/datasets/population/master/data/population.csv"
records = list(csv.DictReader(requests.get(url).text.splitlines()))

# Filter for year 2020
pop_2020 = list(filter(lambda r: r["Year"] == "2020", records))

# Create (Country, Population) tuples
pop_tuples = [(r["Country Name"], int(float(r["Value"]))) for r in pop_2020]

# Sort by population descending
top_countries = sorted(pop_tuples, key=lambda x: x[1], reverse=True)

print("\nTop 5 Most Populous Countries (2020):")
for name, val in top_countries[:5]:
    print(f"{name}: {val:,}")

total_world_pop = reduce(lambda a, b: a + b[1], top_countries, 0)
print("\nTotal World Population (2020):", f"{total_world_pop:,}")

african_countries = [x for x in top_countries if "Africa" in x[0]]
if african_countries:
    avg_africa = reduce(lambda a, b: a + b[1], african_countries, 0) / len(african_countries)
    print("Average Population (African Countries):", round(avg_africa))
else:
    print("No African countries found in the dataset.")

print("Data Immutability Check:")
print("Before Sorting:", pop_tuples[0])
print("After Sorting:", top_countries[0])


# ============================================================
# QUESTION 5a: Multithreading Example
# ============================================================

import threading, time

def show_numbers(label):
    for n in range(1, 6):
        print(f"{label}: {n}")
        time.sleep(1)

threads = [threading.Thread(target=show_numbers, args=(f"Worker-{i}",)) for i in range(1, 4)]

for t in threads: t.start()
for t in threads: t.join()

print("✅ All threads have completed execution.")


# ============================================================
# QUESTION 5b: Concurrent Data Fetching & Processing
# ============================================================

import pandas as pd
import io
import multiprocessing

DATASETS = {
    "population": "https://raw.githubusercontent.com/datasets/population/master/data/population.csv",
    "covid": "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/latest/owid-covid-latest.csv",
    "temperature": "https://datahub.io/core/global-temp/r/annual.csv"
}

shared_data = {}
lock = threading.Lock()

def download_file(label, url):
    print(f"Downloading {label} dataset...")
    content = requests.get(url).text
    with lock:
        shared_data[label] = content
    print(f"Finished: {label}")

threads = [threading.Thread(target=download_file, args=(n, u)) for n, u in DATASETS.items()]

start_time = time.perf_counter()
for t in threads: t.start()
for t in threads: t.join()
download_time = time.perf_counter() - start_time

print("\n✅ All datasets downloaded successfully.\n")

# Convert to DataFrames
pop_df = pd.read_csv(io.StringIO(shared_data["population"]))
covid_df = pd.read_csv(io.StringIO(shared_data["covid"]))
temp_df = pd.read_csv(io.StringIO(shared_data["temperature"]))

def compute_total_population():
    total = pop_df[pop_df["Year"] == 2020]["Value"].sum()
    with lock:
        print(f"🌍 Total Population (2020): {int(total):,}")

def compute_covid_cases():
    total_cases = covid_df["total_cases"].sum(skipna=True)
    with lock:
        print(f"🦠 Total COVID-19 Cases: {int(total_cases):,}")

def compute_avg_temp():
    mean_temp = temp_df["Mean"].mean()
    with lock:
        print(f"🌡️ Average Global Temperature: {mean_temp:.2f} °C")

workers = [
    threading.Thread(target=compute_total_population),
    threading.Thread(target=compute_covid_cases),
    threading.Thread(target=compute_avg_temp)
]

for t in workers: t.start()
for t in workers: t.join()

print("✅ Concurrent data processing complete.\n")


# ============================================================
# QUESTION 6: Emerging Paradigms (Async & Cloud)
# ============================================================

import asyncio
import aiohttp
import aiofiles

# ----------------------------
# PART A: Basic GitHub API Call
# ----------------------------
print("=== GitHub User Info ===")
gh_url = "https://api.github.com/users/octocat"
resp = requests.get(gh_url)
info = resp.json()
print("Username:", info["login"])
print("Public Repos:", info["public_repos"])
print("Profile URL:", info["html_url"])
print("-" * 50)


# ----------------------------
# PART B: Asynchronous API Calls
# ----------------------------
print("=== Async GitHub User Fetch ===")

users = ["octocat", "torvalds", "mojombo", "defunkt", "pjhyett"]

async def fetch_user_data(session, username):
    async with session.get(f"https://api.github.com/users/{username}") as response:
        return await response.json()

async def get_all_users():
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_user_data(session, user) for user in users]
        results = await asyncio.gather(*tasks)
        top = sorted(results, key=lambda x: x.get("public_repos", 0), reverse=True)
        print("\nTop GitHub Users by Repos:")
        for u in top:
            print(f"{u['login']}: {u['public_repos']} repos")
        return top

await get_all_users()


# ----------------------------
# PART C: Weather + GitHub Integration
# ----------------------------
print("\n=== Combined GitHub & Weather Data ===")

async def fetch_weather(session):
    api = "https://api.open-meteo.com/v1/forecast?latitude=0.3&longitude=32.6&current_weather=true"
    async with session.get(api) as res:
        return await res.json()

async def combined_data():
    async with aiohttp.ClientSession() as session:
        user_tasks = [fetch_user_data(session, u) for u in users]
        weather_task = fetch_weather(session)

        *user_info, weather_data = await asyncio.gather(*user_tasks, weather_task)

        top_user = max(user_info, key=lambda x: x.get("public_repos", 0))
        w = weather_data["current_weather"]

        print(f"Top User: {top_user['login']} ({top_user['public_repos']} repos)")
        print(f"Weather in Kampala: {w['temperature']}°C, Wind: {w['windspeed']} km/h")
        print("-" * 50)

await combined_data()


# ----------------------------
# PART D: Async Retry & Logging
# ----------------------------
print("\n=== Async Retry and Logging ===")

async def fetch_with_retry(session, url, retries=3, delay=1):
    """Retries a failed request up to `retries` times."""
    for attempt in range(1, retries + 1):
        try:
            async with session.get(url) as resp:
                if resp.status == 200:
                    return await resp.json()
                raise Exception(f"HTTP {resp.status}")
        except Exception as e:
            if attempt < retries:
                print(f"Attempt {attempt} failed ({e}), retrying...")
                await asyncio.sleep(delay)
            else:
                print(f"❌ Failed after {retries} retries.")
                return None

async def write_log(message):
    async with aiofiles.open("api_activity_log.txt", "a") as f:
        await f.write(f"[{time.strftime('%H:%M:%S')}] {message}\n")

async def bonus_async_main():
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(
            *[fetch_with_retry(session, f"https://api.github.com/users/{u}") for u in users]
        )

        valid_data = [r for r in results if r]
        for entry in valid_data:
            msg = f"{entry['login']}: {entry['public_repos']} repos"
            print(msg)
            await write_log(msg)

        # Fetch and log weather info
        weather = await fetch_with_retry(
            session,
            "https://api.open-meteo.com/v1/forecast?latitude=0.3&longitude=32.6&current_weather=true"
        )
        if weather:
            w = weather["current_weather"]
            summary = f"Weather -> Temp: {w['temperature']}°C, Wind: {w['windspeed']} km/h"
            print(summary)
            await write_log(summary)

        if valid_data:
            top_user = max(valid_data, key=lambda x: x["public_repos"])
            summary = f"Top GitHub User: {top_user['login']} ({top_user['public_repos']} repos)"
            print(summary)
            await write_log(summary)

await bonus_async_main()
print("\n✅ Async tasks completed. Logs saved to 'api_activity_log.txt'.")
