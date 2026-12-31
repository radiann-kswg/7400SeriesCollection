"""R5 must confine both special circuits to their assigned sites."""
import unittest
import generate_bank as bank


def inspect(parts):
    bank.bank_nets(parts,6)
    assert parts["R191"][1]=="60k4 1%"
    assert all(parts[f"R{i}91"][1]=="82k 1%" for i in range(2,7))
    assert parts["J113"][2]==["AVIC","AP24"]
    assert parts["J114"][2]==["AP12","AGND"]
    assert parts["J204"][2]==["B"+v for v in
        "FC2 FC1 RNG1 CX1A CX1B B1 Y1 GND GND Y2 B2 CX2A CX2B RNG2 VIC VIC".split()]
    for n in ("FC2","FC1","RNG1","RNG2"):
        assert sum([p[2]==["BVIC","B"+n] and p[1]=="1k5 1%" for p in parts.values()])==1
        assert sum([p[2]==["B"+n,"BGND"] and p[1]=="1k 1%" for p in parts.values()])==1
    for n,cap in [(1,"10n"),(2,"22n")]:
        assert parts[f"C20{n+3}"][1:3]==(cap,[f"BCX{n}A",f"BCX{n}B"])
        assert sum(len([net for net in p[2] if net.startswith(f"BCX{n}")]) for p in parts.values())==4
        assert sum(f"BY{n}" in p[2] for p in parts.values())==2
    for ref in ("C201","C203"):
        assert parts[ref][1:3]==("100n",["BVIC","BGND"])


class CCP8(unittest.TestCase):
    def test_sites(self):
        parts=bank.design(6,ccp8=True)[0]
        inspect(parts)
        old=bank.design(6)[0]
        for ref,item in old.items():
            if item[2][0][0] in "CDEF":
                self.assertEqual(parts[ref],item)
        for ref in ("J113","J114","J204","C204","R191"):
            broken=parts.copy()
            kind,val,nets,*rest=parts[ref]
            broken[ref]=(kind,val,nets[::-1],*rest)
            if ref=="R191":
                broken[ref]=old[ref]
            with self.assertRaises(AssertionError):
                inspect(broken)

    def test_no_ten_station_variant(self):
        with self.assertRaises(ValueError):
            bank.design(10,ccp8=True)


if __name__=="__main__":
    unittest.main()
