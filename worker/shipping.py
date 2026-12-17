import os

import shippo
from shippo.models import components

client = shippo.Shippo(api_key_header=os.environ["SHIPPO_API_TOKEN"])

WAREHOUSE = components.AddressCreateRequest(
    name="Larkfield Roastery", street1="100 Example Ave", city="Portland", state="OR", zip="97201", country="US"
)


def buy_label(address: dict) -> dict:
    shipment = client.shipments.create(
        components.ShipmentCreateRequest(
            address_from=WAREHOUSE,
            address_to=components.AddressCreateRequest(**address),
            parcels=[components.ParcelCreateRequest(length="8", width="5", height="3", distance_unit="in", weight="1", mass_unit="lb")],
        )
    )
    rate = min(shipment.rates, key=lambda r: float(r.amount))
    tx = client.transactions.create(components.TransactionCreateRequest(rate=rate.object_id))
    return {"tracking_number": tx.tracking_number, "tracking_url": tx.tracking_url_provider}
