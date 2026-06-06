import pandas as pd
import plotly.express as px
import os

def generate_screenshots():
    print("Loading data...")
    url = "https://raw.githubusercontent.com/fivethirtyeight/data/master/college-majors/recent-grads.csv"
    df = pd.read_csv(url)
    df = df.dropna(subset=['Total', 'ShareWomen', 'Unemployment_rate'])

    os.makedirs('screenshots', exist_ok=True)

    print("Generating Figure 1: Top 10 Majors by Median Earnings...")
    top_10 = df.nlargest(10, 'Median')
    fig1 = px.bar(
        top_10, 
        x='Median', 
        y='Major', 
        orientation='h', 
        color='Major_category', 
        title="Top 10 Majors by Median Earnings",
        text_auto='.2s'
    )
    fig1.update_layout(yaxis={'categoryorder':'total ascending'})
    fig1.write_image("screenshots/top_10_majors.png", width=1200, height=800)

    print("Generating Figure 2: Unemployment vs Earnings...")
    fig2 = px.scatter(
        df, 
        x='Unemployment_rate', 
        y='Median', 
        size='Total', 
        color='Major_category', 
        hover_name='Major', 
        title="Median Earnings vs Unemployment Rate",
        labels={"Unemployment_rate": "Unemployment Rate", "Median": "Median Earnings ($)"}
    )
    fig2.write_image("screenshots/unemployment_vs_earnings.png", width=1200, height=800)

    print("Generating Figure 3: Gender Breakdown vs Earnings...")
    fig3 = px.scatter(
        df, 
        x='ShareWomen', 
        y='Median', 
        size='Total', 
        color='Major_category', 
        hover_name='Major', 
        title="Median Earnings vs Share of Women",
        labels={"ShareWomen": "Share of Women (0.0 to 1.0)", "Median": "Median Earnings ($)"}
    )
    fig3.write_image("screenshots/gender_vs_earnings.png", width=1200, height=800)

    print("Screenshots successfully generated in the 'screenshots' folder!")

if __name__ == "__main__":
    generate_screenshots()
