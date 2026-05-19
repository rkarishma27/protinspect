from rich.console import Console
from rich.table import Table

console = Console()


def show_chain_table(data):

    table = Table(
        title="Chain Information"
    )

    table.add_column(
        "Chain Count",
        justify="center"
    )

    table.add_column(
        "Chain IDs",
        justify="center"
    )

    table.add_row(
        str(data["chain_count"]),
        ", ".join(data["chain_ids"])
    )

    console.print(table)


def show_resolution(resolution):

    table = Table(
        title="Resolution"
    )

    table.add_column(
        "Resolution (Å)",
        justify="center"
    )

    table.add_row(
        str(resolution)
    )

    console.print(table)


def show_ligands(data):

    table = Table(
        title="Ligands"
    )

    table.add_column(
        "Ligand Present"
    )

    table.add_column(
        "Ligand IDs"
    )

    ligands = ", ".join(
        data["ligands"]
    )

    table.add_row(
        str(data["ligand_present"]),
        ligands
    )

    console.print(table)


def show_missing_residues(data):

    table = Table(
        title="Missing Residues"
    )

    table.add_column(
        "Residue"
    )

    table.add_column(
        "Chain"
    )

    table.add_column(
        "Position"
    )

    for item in data:

        table.add_row(
            item["residue"],
            item["chain"],
            str(item["position"])
        )

    console.print(table)