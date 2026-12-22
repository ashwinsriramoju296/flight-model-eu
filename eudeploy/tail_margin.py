"""flight-model-eu: static margin and trim sanity check."""
import sys


def static_margin(cg_pct_mac, ac_pct_mac):
    return round(ac_pct_mac - cg_pct_mac, 2)


def verdict(margin):
    if margin < 0:
        return "unstable, CG aft of the aerodynamic centre"
    if margin < 5:
        return "too tight for a transport, expect pitch sensitivity"
    if margin > 25:
        return "very nose heavy, high trim drag"
    return "inside the usual 5 to 25 pct band"


def selftest():
    assert static_margin(25.0, 33.0) == 8.0
    assert verdict(8.0).startswith("inside")
    assert verdict(-2).startswith("unstable")
    assert verdict(3).startswith("too tight")
    assert verdict(30).startswith("very nose")
    print("selftest OK")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        m = static_margin(25.0, 33.0)
        print(f"static margin {m} pct MAC: {verdict(m)}")
