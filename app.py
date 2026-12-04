from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="test API", version="1.0.0")

items: dict[int, dict] = {}
_next_id = 1


class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)


class ItemOut(ItemIn):
    id: int


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/items", response_model=list[ItemOut])
def list_items() -> list[dict]:
    return list(items.values())


@app.post("/items", response_model=ItemOut, status_code=201)
def create_item(payload: ItemIn) -> dict:
    global _next_id
    item = {"id": _next_id, "name": payload.name, "price": payload.price}
    items[_next_id] = item
    _next_id += 1
    return item


@app.get("/items/{item_id}", response_model=ItemOut)
def get_item(item_id: int) -> dict:
    item = items.get(item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


# @app.delete("/items/{items.id}")
# def delete_item(item_id: int):
#     if item_id not in items:
#         raise HTTPException(
#             status_code=404,
#             detail="item not found"
#         )
#     del items[item_id]
#     return {"message": "item deleted"}