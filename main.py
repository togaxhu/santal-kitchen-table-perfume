import os

TEXT = """Santal-style perfume, 100 g (inspired by, not affiliated with Le Labo)
79 g perfumer's alcohol, 2 g distilled water, 7 g sandalwood oil, 3 g cedarwood oil, 4 g ambroxan 10% solution, 2 g orris butter 10% dilution (iris), 0.5 g cardamom oil, 1 g violet leaf 10% dilution, 1 g leather accord, 0.5 g cypriol (papyrus) oil.
You need a 0.1 g scale and glass bottles.
1) Weigh sandalwood, cedar, ambroxan, orris, leather and cypriol into the bottle; add cardamom and violet leaf last so their bright notes survive. Pour in alcohol, then water; cap, shake 1 minute.
2) Macerate 4 weeks in a dark cupboard, shaking daily week one, then weekly; woods and ambrox deepen as cardamom softens. Chill overnight, coffee-filter into the spray bottle, label ingredients/date, cure 2 weeks, then spray, don't rub.
Safety: patch-test a drop on the inner elbow, wait 24 hours, stop if it itches or reddens. Never apply undiluted oils; keep from eyes, flames and children; check each material's IFRA leave-on limit."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
