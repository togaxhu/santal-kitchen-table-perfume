import os

TEXT = """Santal-style perfume, 100 g batch (inspired by, not affiliated with Le Labo)
80 g perfumer's alcohol, 2 g distilled water, 6 g sandalwood oil, 3 g cedarwood oil, 3 g ambroxan 10% solution, 2 g orris butter 10% dilution, 1.5 g cardamom oil, 1 g violet leaf 10% dilution, 1 g leather accord, 0.5 g cypriol (papyrus) oil.
1) Weigh everything into a clean glass bottle; add oils to the alcohol, then the water. Cap and shake 1 minute.
2) Macerate in a dark cupboard 4 weeks, shaking daily the first week. Rest 2 more weeks to cure; the woods and ambrox deepen and the cardamom softens.
3) Optional: chill overnight and coffee-filter into a spray bottle. Label with the date.
Safety: patch-test a drop on the inner elbow and wait 24 hours before wearing; stop if it itches or reddens. Never apply the undiluted oils, keep away from eyes and flames, and check each material's IFRA limit for leave-on use."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
