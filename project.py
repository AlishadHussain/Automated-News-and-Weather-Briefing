import requests
from datetime import datetime

# === API KEYS ===
NEWS_API_KEY = "e3cb6804d29048afb96e55428b925a68"       # <-- replace with your real key
WEATHER_API_KEY = "040a451efddb0a3c2207ddf8208ccb6a" # <-- replace with your real key

# === USER SETTINGS ===
CITY = "Alappuzha"
COUNTRY = "IN"
NEWS_COUNTRY = "US"
NUM_HEADLINES = 5


def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country={NEWS_COUNTRY}&apiKey={NEWS_API_KEY}"
    response = requests.get(url)
    data = response.json()
    if response.status_code != 200 or "articles" not in data:
        return f"⚠️ Could not fetch news. Reason: {data.get('message', 'Unknown error')}"

    articles = data.get("articles", [])[:NUM_HEADLINES]
    news_list = []
    for article in articles:
        title = article.get("title", "No Title")
        source = article.get("source", {}).get("name", "Unknown Source")
        url = article.get("url", "")
        news_list.append(f"📰 {title} ({source})\n🔗 {url}\n")
    return "\n".join(news_list)


def get_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY},{COUNTRY}&units=metric&appid={WEATHER_API_KEY}"
    response = requests.get(url)
    data = response.json()

    # Uncomment this line to see what the API actually returns
    # print("DEBUG WEATHER RESPONSE:", data)

    # Check if API failed (invalid key, city not found, etc.)
    if response.status_code != 200 or "weather" not in data:
        return f"⚠️ Could not fetch weather data. Reason: {data.get('message', 'Unknown error')}"

    # Extract values safely
    weather = data["weather"][0].get("description", "N/A").title()
    temp = data["main"].get("temp", "N/A")
    feels_like = data["main"].get("feels_like", "N/A")
    humidity = data["main"].get("humidity", "N/A")

    return (
        f"🌤 Weather in {CITY}:\n"
        f"• Condition: {weather}\n"
        f"• Temperature: {temp}°C (Feels like {feels_like}°C)\n"
        f"• Humidity: {humidity}%\n"
    )


def generate_report():
    today = datetime.now().strftime("%A, %d %B %Y")
    news = get_news()
    weather = get_weather()

    report = (
        f"📅 Good Morning! Here's your Daily Briefing for {today}\n\n"
        f"{weather}\n"
        f"🗞 Top News Headlines:\n{news}"
    )

    with open("daily_briefing.txt", "w", encoding="utf-8") as file:
        file.write(report)

    print("✅ Daily briefing generated successfully!\n")
    print(report)


if __name__ == "__main__":
    generate_report()
