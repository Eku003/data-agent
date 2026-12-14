from chart import create_chart

months = ["Jan", "Feb", "Mar", "Apr", "May"]

aqi_values = [120, 150, 110, 180, 140]

# Test bar chart
print(create_chart(
    months,
    aqi_values,
    "Monthly AQI Comparison",
    "Month",
    "AQI",
    chart_type="bar",
    filename="bar_chart.png"
))

# Test line chart
print(create_chart(
    months,
    aqi_values,
    "Monthly AQI Trend",
    "Month",
    "AQI",
    chart_type="line",
    filename="line_chart.png"
))