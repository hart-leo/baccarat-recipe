import os

RECIPE = """Baccarat Rouge 540, inspired-by home recipe (10 ml, about 20%)

Materials: ambroxan 10% in DPG, Iso E Super, Hedione, ethyl maltol 5%, saffron tincture, jasmine 10%, fir balsam, cedarwood, oakmoss 10%, perfumer's alcohol, 10 ml bottle. 20 drops is about 1 ml.

Concentrate, 40 drops (2 ml): ambroxan 14, Iso E Super 10, Hedione 6, ethyl maltol 4, saffron 2, jasmine 1, fir balsam 1, cedarwood 1, oakmoss 1. Ambroxan plus Iso E Super make the amber glow; Hedione and jasmine lift it; saffron sparkles; ethyl maltol sweetens; fir, cedar and oakmoss keep it dry.

Mix base first (ambroxan, Iso E Super, ethyl maltol, oakmoss, cedar, fir), then Hedione, jasmine, saffron last. Rest 48 hours, add 8 ml alcohol, shake. Macerate 3-4 weeks cool and dark, shaking daily in week one; settled when saffron stops shouting and amber hums. Harsh at week two? Wait, never add saffron.

Patch-test, then 1-2 sprays on pulse points; it projects. Store cool and dark. Original blend from the public notes."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
