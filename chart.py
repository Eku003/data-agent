
import matplotlib.pyplot as plt


def create_chart(
    labels,
    values,
    title,
    x_label,
    y_label,
    chart_type="bar",
    filename="chart.png"
):

    plt.figure(figsize=(10, 5))

    if chart_type == "bar":
        plt.bar(labels, values)

    elif chart_type == "line":
        plt.plot(labels, values, marker="o")

    else:
        return "Error: Unsupported chart type."

    plt.title(title)
    plt.xlabel(x_label)
    plt.ylabel(y_label)

    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(filename)
    plt.close()

    return f"Chart saved as {filename}"
