# network_data.py

def get_energy_network():
    """
    Returns a sample renewable energy transmission network.
    Nodes:
        S  - Super Source (all energy sources)
        A  - Solar Plant
        B  - Wind Farm
        C  - Substation
        D  - Industrial Area
        T  - Super Sink (all consumers)
    """

    graph = {
        'S': {'A': 20, 'B': 15},
        'A': {'C': 10, 'D': 5},
        'B': {'C': 10},
        'C': {'T': 15},
        'D': {'T': 10},
        'T': {}
    }
    return graph
