from typing import TypedDict


class ClientData(TypedDict):
    name: str
    orders: list[dict[str, int]]


def add_client(name: str, history: dict[int, ClientData]) -> None:
    client_id: int = len(history) + 1
    history[client_id] = {'name': name, 'orders': []}


def make_order(client_id: int,
               history: dict[int, ClientData],
               order_details: dict[str, int]
               ) -> None:
    history[client_id]['orders'].append(order_details)


def get_history(client_id: int,
                history: dict[int, ClientData]
                ) -> list[dict[str, int]]:
    return history[client_id]['orders']


client_history: dict[int, ClientData] = {}

add_client('Roman', client_history)
make_order(1, client_history, {'order_id': 1, 'amount': 100})
print(get_history(1, client_history))
