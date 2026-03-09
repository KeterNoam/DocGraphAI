def build_graph(data):

    nodes = []
    edges = []

    invoice_id = "invoice_1"

    nodes.append({"id": invoice_id, "type": "Invoice"})

    for key, value in data.items():

        node_id = f"{key}_{value}"

        nodes.append({
            "id": node_id,
            "type": key,
            "value": value
        })

        edges.append({
            "from": invoice_id,
            "to": node_id,
            "relation": key
        })

    return {
        "nodes": nodes,
        "edges": edges
    }