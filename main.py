"""Print a short excuse for waking up two hours late."""


def excuse():
    parts = [
        "Boss, my alarm clock unionized overnight and demanded",
        "weekends off, so it slept in and dragged me along.",
    ]
    return " ".join(parts)


if __name__ == "__main__":
    print(excuse())
