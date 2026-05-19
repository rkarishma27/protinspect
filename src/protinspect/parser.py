from Bio.PDB import PDBParser


def load_structure(file_path):
    parser = PDBParser(QUIET=True)

    structure = parser.get_structure(
        "protein",
        file_path
    )

    return structure