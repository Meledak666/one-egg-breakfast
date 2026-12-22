"""One egg, treated like a tasting menu."""

LINE = (
    "One egg, upgraded: soft-scramble it in brown butter, fold over whipped "
    "feta, top with chilli crisp, chives and lemon zest; serve on sourdough "
    "at 8:15 like it costs $14."
)


def breakfast():
    return LINE


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(breakfast())
