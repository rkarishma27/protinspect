from .parser import load_structure


def count_chains(file_path):
    """
    Count number of chains.
    """

    structure = load_structure(file_path)

    chains = list(structure.get_chains())

    return {
        "chain_count": len(chains),
        "chain_ids": [c.id for c in chains]
    }


def get_resolution(file_path):
    """
    Get experimental resolution.
    """

    structure = load_structure(file_path)

    resolution = structure.header.get(
        "resolution"
    )

    return resolution


def detect_ligands(file_path):
    """
    Detect ligands in structure.
    """

    structure = load_structure(file_path)

    ligands = []

    excluded = [
        "HOH",
        "WAT"
    ]

    for model in structure:
        for chain in model:
            for residue in chain:

                if residue.id[0] != " ":

                    ligand_name = residue.resname

                    if ligand_name not in excluded:
                        ligands.append(
                            ligand_name
                        )

    unique_ligands = list(
        set(ligands)
    )

    return {
        "ligand_present":
            len(unique_ligands) > 0,

        "ligands":
            unique_ligands
    }


def get_ligand_ids(file_path):
    """
    Return ligand IDs with chain and position.
    """

    structure = load_structure(file_path)

    ligand_data = []

    excluded = [
        "HOH",
        "WAT"
    ]

    for model in structure:
        for chain in model:
            for residue in chain:

                if residue.id[0] != " ":

                    ligand = residue.resname

                    if ligand not in excluded:

                        ligand_data.append({
                            "id": ligand,
                            "chain": chain.id,
                            "position":
                                residue.id[1]
                        })

    return ligand_data


def get_missing_residues(file_path):
    """
    Parse REMARK 465 section.
    """

    missing_residues = []

    with open(file_path, "r") as file:

        lines = file.readlines()

    for line in lines:

        if line.startswith("REMARK 465"):

            parts = line.split()

            if len(parts) >= 5:

                try:
                    residue = parts[2]
                    chain = parts[3]
                    position = int(parts[4])

                    missing_residues.append({
                        "residue": residue,
                        "chain": chain,
                        "position": position
                    })

                except:
                    continue

    return missing_residues