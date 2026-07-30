def line():
    print("=" * 80)


def title(text):
    line()
    print(text.center(80))
    line()


def subtitle(text):
    print(f"\n{text}")
    print("-" * len(text))


def currency(value):
    return f"${value:,.2f}"


def percentage(value):
    return f"{value:.2f}%"