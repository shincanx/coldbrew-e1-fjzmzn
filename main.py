import os

TEXT = (
    "80g coffee, breadcrumb-coarse, +480g 20°C water (1:6). Stir 10s, "
    "steep 15h at 20°C. Paper-filter. Mix 50g +100g water (1:2). "
    "Secret: discard first 20g—it carries bitter fines."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
