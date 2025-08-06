import pandas as pd
import plotly.express as px

#import configparser


#config = configparser.ConfigParser()
#config.read('config.ini')
#childVictims = config['paths']['child_victims']
df = pd.read_csv('C:/Users/dpava/source/SPCC/victims.csv')  

df.columns = [
    "State", "2019", "2020", "2021", "2022", "2023", "Percent"
]

# Strip spaces (just in case) and convert numeric strings with commas
df["2023"] = df["2023"].astype(str).str.replace(",", "").astype(float)

# Create state abbreviation map for Plotly
state_abbrev = {
    'Alabama': 'AL', 'Alaska': 'AK', 'Arizona': 'AZ', 'Arkansas': 'AR',
    'California': 'CA', 'Colorado': 'CO', 'Connecticut': 'CT', 'Delaware': 'DE',
    'District of Columbia': 'DC', 'Florida': 'FL', 'Georgia': 'GA', 'Hawaii': 'HI',
    'Idaho': 'ID', 'Illinois': 'IL', 'Indiana': 'IN', 'Iowa': 'IA', 'Kansas': 'KS',
    'Kentucky': 'KY', 'Louisiana': 'LA', 'Maine': 'ME', 'Maryland': 'MD',
    'Massachusetts': 'MA', 'Michigan': 'MI', 'Minnesota': 'MN', 'Mississippi': 'MS',
    'Missouri': 'MO', 'Montana': 'MT', 'Nebraska': 'NE', 'Nevada': 'NV',
    'New Hampshire': 'NH', 'New Jersey': 'NJ', 'New Mexico': 'NM',
    'New York': 'NY', 'North Carolina': 'NC', 'North Dakota': 'ND', 'Ohio': 'OH',
    'Oklahoma': 'OK', 'Oregon': 'OR', 'Pennsylvania': 'PA', 'Rhode Island': 'RI',
    'South Carolina': 'SC', 'South Dakota': 'SD', 'Tennessee': 'TN', 'Texas': 'TX',
    'Utah': 'UT', 'Vermont': 'VT', 'Virginia': 'VA', 'Washington': 'WA',
    'West Virginia': 'WV', 'Wisconsin': 'WI', 'Wyoming': 'WY'
}

# Add abbreviation column
df["State"] = df["State"].str.strip()
df["state_code"] = df["State"].map(state_abbrev)

# Drop rows where abbreviation wasn't found (e.g. bad spellings)
df = df.dropna(subset=["state_code"])

# Build heat map
fig = px.choropleth(
    df,
    locations="state_code",
    locationmode="USA-states",
    color="2023",
    scope="usa",
    color_continuous_scale="Reds",
    labels={"2023": "Victim Count"},
    title="U.S. Victim Count by State (2023)"
)

fig.write_html("us_victims_heatmap_2023.html")
print("✅ Saved heatmap to us_victims_heatmap_2023.html")