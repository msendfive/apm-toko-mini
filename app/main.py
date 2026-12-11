import logging
import random
import time

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
log = logging.getLogger("toko")

app = FastAPI(title="Toko Mini")

PRODUK = [
    {"id": 1, "nama": "Kopi Arabika", "harga": 50000},
    {"id": 2, "nama": "Teh Hijau", "harga": 30000},
    {"id": 3, "nama": "Gula Aren", "harga": 20000},
]
ORDERS = []


class Order(BaseModel):
    produk_id: int
    jumlah: int = 1


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/produk")
def daftar_produk():
    log.info("daftar produk diminta")
    return PRODUK


@app.post("/order")
def buat_order(order: Order):
    produk = next((p for p in PRODUK if p["id"] == order.produk_id), None)
    if produk is None:
        log.warning("order gagal: produk %s tidak ada", order.produk_id)
        raise HTTPException(status_code=404, detail="Produk tidak ditemukan")
    data = {
        "id": len(ORDERS) + 1,
        "produk": produk["nama"],
        "jumlah": order.jumlah,
        "total": produk["harga"] * order.jumlah,
    }
    ORDERS.append(data)
    log.info("order dibuat: %s", data)
    return data


# Endpoint sengaja bermasalah (bahan latihan analisis)
@app.get("/lambat")
def lambat():
    durasi = random.uniform(1, 3)
    time.sleep(durasi)
    log.info("endpoint lambat selesai dalam %.2f detik", durasi)
    return {"durasi": round(durasi, 2)}


@app.get("/error")
def error_acak():
    if random.random() < 0.3:
        log.error("error acak terjadi")
        raise HTTPException(status_code=500, detail="Terjadi kesalahan internal")
    return {"status": "berhasil"}