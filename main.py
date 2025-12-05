import streamlit as sl

sl.set_page_config(page_title="Personal CO2 Calculator", layout="centered")
sl.title("Personal CO2 Footprint Calculator")
sl.write("""
Track your weekly carbon footprint based on your lifestyle choices.
Factors considered: Transportation (Driving), Diet (Meat Consumption), Home Energy (AC Usage), and Recycling Habits.
""")

sl.image("car.png", width=300)
sl.header("Transportation")
miles_driven = sl.slider(
    "How many miles do you drive per week?",
    min_value=0, max_value=500, value=100,
)

sl.image("meat.png", width=300)
sl.header("Diet")
meat_kg = sl.slider(
    "How many kilograms of meat do you consume per week? (One steak is about 1/4 kg)",
    min_value=0, max_value=7, value=1,
)

sl.image("ac.png", width=300)
sl.header("Home Energy (AC)")
ac_hours = sl.slider(
    "Approximate hours you run air-conditioning per week?",
    min_value=0, max_value=168, value=20,
)

sl.image("recycling.png", width=300)
sl.header("Recycling Habits")
recycling_habits = sl.slider(
    "How good are your recycling habits on a scale of 0 (Don't recycle) to 10 (Recycle everything!)?",
    min_value=0, max_value=10, value=5,
)

# CO2 emissions from a gallon of gasoline: 8,887 grams CO2/ gallon
# The average gasoline vehicle on the road today has a fuel economy of about 22.2 miles per gallon 
# Source: https://www.epa.gov/greenvehicles/greenhouse-gas-emissions-typical-passenger-vehicle

grams_CO2_per_mile = 8887 / 22.2
car_emissions_grams = miles_driven * grams_CO2_per_mile
car_emissions_kg = car_emissions_grams / 1000

# One steak is about 225 grams or 0.225 kg of meat
# Source: https://www.mccaskiebutcher.co.uk/about/guide-to-meat-weights/
# About 99.48 kg CO2 per kg of beef
# Source: https://ourworldindata.org/environmental-impacts-of-food#:~:text=Producing%20a%20kilogram%20of%20beef,difference%20between%20these%20two%20foods.

diet_emissions_kg = meat_kg * 99.48

# Typical 2,000 square-foot home usually needs 3-ton central A/C system. On average, this uses around 2.15 kWh of energy per hour.
# Source: https://www.wilsonoilandpropane.com/blog/does-central-air-use-a-lot-of-electricity/
# 1 kWh of electricity at OSU zip 97331 produces about 0.288 kg CO2
# Source: https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator#results

ac_energy_kwh = ac_hours * 2.15
ac_emissions_kg = ac_energy_kwh * 0.288

# Recycling recyclable materials can reduce CO2 emissions by about 903.5 kg per year
# Source: https://www.scrappzero.com/resources/post/recycling-co2#:~:text=That%20means%20our%20example%20person,of%20our%20planet%20%E2%80%94%20every%20day.

recycling_reduction_kg_per_week = 903.5 / 52
recycling_factor = recycling_habits / 10
recycling_savings_kg = recycling_reduction_kg_per_week * recycling_factor

total_emissions_kg = (car_emissions_kg + diet_emissions_kg + ac_emissions_kg) - recycling_savings_kg

if total_emissions_kg < 0:
    total_emissions_kg = 0

sl.header("Your Estimated Weekly Carbon Footprint Based on These Factors")
sl.metric("Total CO2 Emissions", f"{total_emissions_kg:.1f} kg CO2/week")

# The average American carbon footprint is estimated to be around 16 tons per year
# Source: https://greenly.earth/en-us/blog/company-guide/what-is-the-average-american-carbon-footprint-and-how-to-reduce-it

us_avg_kg_per_week = 16000 / 52

# Above average mark is 20% higher while below average mark is 20% lower
below_avg_mark = us_avg_kg_per_week * 0.8
above_avg_mark = us_avg_kg_per_week * 1.2

if total_emissions_kg < below_avg_mark:
    sl.success("Your carbon footprint is below average!")
elif total_emissions_kg > above_avg_mark:
    sl.error("Your carbon footprint is above average!")
else:
    sl.info("Your carbon footprint is around average!")

sl.subheader("How can you change your footprint?")

# Average miles driven per person per year in Oregon 11,780 miles
# Source: https://www.trustedchoice.com/insurance-articles/wheels-wings-motors/average-miles-driven-per-year/

average_miles_per_week = 11780 / 52

sl.write(f"- **Transportation:** The average American drives about {average_miles_per_week:.0f} miles per week.")
if miles_driven > average_miles_per_week:
    sl.write(":red[Consider reducing your driving or using public transportation to lower your emissions.]")
else:
    sl.write(":green[Great job driving less than average!]")

# Average meat consumption per person per week in the U.S. is 3.6 pounds
# Source: https://www.fourpawsusa.org/our-stories/press-releases/meat-is-eating-up-the-planet#:~:text=On%20average%2C%20a%20person%20in,of%20meat%20in%20the%20world.

average_meat_kg_per_week = 3.6 * 0.453592

sl.write(f"- **Diet:** The average American consumes about {average_meat_kg_per_week:.1f} kg of meat per week.")
if meat_kg > average_meat_kg_per_week:
    sl.write(":red[Consider reducing your meat consumption or opting for plant-based meals to lower your emissions.]")
else:
    sl.write(":green[Great job consuming less meat than average!]")

sl.write(f"- **Home Energy (AC):** Energy usage varies widely based on location, home size, unit size, and season. Reflect on your usage and consider making a change if your emissions are high.")

# Average recycling rate in the U.S. is about 32%
# Source: https://www.epa.gov/circulareconomy/america-recycles-day

average_recycling_habits = 3.2
sl.write(f"- **Recycling Habits:** The average American recycles about {average_recycling_habits:.1f} out of 10.")

if recycling_habits < average_recycling_habits:
    sl.write(":red[Consider improving your recycling habits to lower your emissions.]")
else:
    sl.write(":green[Great job recycling more than average!]")
