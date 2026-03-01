import requests
from rich.console import Console
from rich.table import Table
from rich import box

console = Console()

console.print("[bold green] Welcome to My Weather App 🌤[/bold green]")

city = input("Input your city: ")
url = f"https://wttr.in/{city}?format=j1"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    current = data['current_condition'][0]

    condition = current['weatherDesc'][0]['value']
    temperature = current['temp_C']
    humidity = current['humidity']
    wind_speed = current['windspeedKmph']
    pressure = current['pressure']
    uv_index = current['uvIndex']
    visibility = current['visibility']

    # Create styled table
    table = Table(title=f"Weather Report for {city}", box=box.DOUBLE)

    table.add_column("Item", style="cyan", justify="left")
    table.add_column("Value", style="magenta", justify="center")

    table.add_row("Condition", condition)
    table.add_row("Temperature (°C)", temperature)
    table.add_row("Humidity (%)", humidity)
    table.add_row("Wind Speed (km/h)", wind_speed)
    table.add_row("Pressure (mb)", pressure)
    table.add_row("UV Index", uv_index)
    table.add_row("Visibility (km)", visibility)

    console.print(table)

else:
    console.print("[bold red]Something went wrong![/bold red]")