from protinspect.analyzer import (
    count_chains,
    get_resolution,
    detect_ligands,
    get_missing_residues
)

file_path = "./examples/1crn.pdb"


def test_chain_count():

    result = count_chains(file_path)

    assert result["chain_count"] == 1
    assert "A" in result["chain_ids"]


def test_resolution():

    result = get_resolution(file_path)

    assert result == 1.5


def test_ligands():

    result = detect_ligands(file_path)

    assert isinstance(
        result["ligands"],
        list
    )


def test_missing_residues():

    result = get_missing_residues(
        file_path
    )

    assert isinstance(
        result,
        list
    )
def test_invalid_file():

    try:
        count_chains(
            "fake_file.pdb"
        )

    except FileNotFoundError:

        assert True