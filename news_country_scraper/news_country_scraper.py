import feedparser
import webbrowser
import os
from datetime import datetime

# Dictionary for country codes with alternative RSS sources
country_feeds = {
    "india": "https://timesofindia.indiatimes.com/rssfeedstopstories.cms",
    "united states": "https://feeds.bbci.co.uk/news/world/us_and_canada/rss.xml",
    "united kingdom": "https://feeds.bbci.co.uk/news/rss.xml",
    "australia": "https://feeds.bbci.co.uk/news/world/australia/rss.xml",
    "canada": "https://feeds.bbci.co.uk/news/world/canada/rss.xml",
    "germany": "https://feeds.bbci.co.uk/news/world/europe/rss.xml",
    "france": "https://feeds.bbci.co.uk/news/world/europe/rss.xml",
    "japan": "https://feeds.bbci.co.uk/news/world/asia/rss.xml",
    "singapore": "https://feeds.bbci.co.uk/news/world/asia/rss.xml",
    "south africa": "https://feeds.bbci.co.uk/news/world/africa/rss.xml"
}

print("🌍 Available countries:")
for country_name in country_feeds:
    print(" -", country_name.title())

country = input("\nEnter country name: ").strip().lower()

if country not in country_feeds:
    print("❌ Country not found! Please choose from the list above.")
    exit()

url = country_feeds[country]

try:
    print(f"\n📡 Fetching news for {country.title()}...")
    
    # Parse the RSS feed
    news_feed = feedparser.parse(url)
    
    if not news_feed.entries:
        print("❌ No news articles found in the RSS feed.")
        exit()
    
    # Create HTML content
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>News Headlines - {country.title()}</title>
        <style>
            body {{
                font-family: 'Arial', sans-serif;
                margin: 0;
                padding: 20px;
                background-color: #f5f5f5;
            }}
            .container {{
                max-width: 800px;
                margin: 0 auto;
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }}
            .header {{
                text-align: center;
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 20px;
                margin-bottom: 30px;
            }}
            .news-item {{
                background: #f8f9fa;
                margin: 15px 0;
                padding: 20px;
                border-radius: 8px;
                border-left: 4px solid #3498db;
                transition: transform 0.2s;
            }}
            .news-item:hover {{
                transform: translateX(5px);
                background: #e8f4fc;
            }}
            .news-title {{
                font-size: 18px;
                font-weight: bold;
                color: #2c3e50;
                margin-bottom: 10px;
            }}
            .news-date {{
                color: #7f8c8d;
                font-size: 14px;
                margin-bottom: 10px;
            }}
            .news-link {{
                color: #3498db;
                text-decoration: none;
                font-weight: bold;
            }}
            .news-link:hover {{
                text-decoration: underline;
                color: #2980b9;
            }}
            .footer {{
                text-align: center;
                margin-top: 30px;
                color: #7f8c8d;
                font-size: 14px;
            }}
            .count-badge {{
                background: #3498db;
                color: white;
                padding: 5px 10px;
                border-radius: 15px;
                font-size: 14px;
                margin-left: 10px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🗞 Top News Headlines</h1>
                <h2>Country: {country.title()}</h2>
                <p>Last updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
                <span class="count-badge">{len(news_feed.entries[:10])} headlines</span>
            </div>
    """
    
    # Add news items to HTML
    for i, entry in enumerate(news_feed.entries[:10], 1):
        title = entry.get('title', 'No title available')
        link = entry.get('link', '#')
        published = entry.get('published', 'Unknown date')
        
        html_content += f"""
            <div class="news-item">
                <div class="news-title">{i}. {title}</div>
                <div class="news-date">📅 {published}</div>
                <a href="{link}" class="news-link" target="_blank">🔗 Read full article</a>
            </div>
        """
    
    # Close HTML content
    html_content += """
            <div class="footer">
                <p>Generated by News Country Scraper • All news from reliable RSS feeds</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    # Save HTML file
    filename = f"news_{country.lower()}.html"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"\n✅ Successfully generated {len(news_feed.entries[:10])} news headlines!")
    print(f"📁 HTML file saved as: {filename}") 
    # Ask if user wants to open the file
    open_file = input("\nWould you like to open the news page in your browser? (y/n): ").strip().lower()
    if open_file in ['y', 'yes']:
        webbrowser.open(f'file://{os.path.abspath(filename)}')
        print("🌐 Opening news page in your browser...")
    
    print(f"\n✨ You can always open '{filename}' in your web browser to view the news!")
        
except Exception as e:
    print(f"❌ Error: {e}")

print("\n🎯 Process completed!")