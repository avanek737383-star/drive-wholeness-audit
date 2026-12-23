import compare_inventories as ci


def test_compare_lists():
    master = {"a.bin": 10, "b.bin": 20, "c.bin": 30}
    mirror = {"a.bin": 10, "b.bin": 5, "d.bin": 40}
    missing, mismatched, extra = ci.compare(master, mirror)
    assert missing == ["c.bin"]
    assert mismatched == ["b.bin"]  # truncated mirror copy
    assert extra == ["d.bin"]


def test_load_inventory_excludes_temp_and_metadata(tmp_path):
    inv = tmp_path / "inv.tsv"
    inv.write_text(
        "Games/smash.wua\t14000000000\n"
        "_TEMP/scratch.bin\t123\n"
        "Games/.DS_Store\t6148\n"
        "bad-line-without-tab\n",
        encoding="utf-8",
    )
    entries = ci.load_inventory(str(inv))
    assert entries == {"Games/smash.wua": 14000000000}
