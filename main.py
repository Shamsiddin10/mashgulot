from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()
origins = [
    "http://localhost:3000",    # React
    "http://localhost:5173",    # Vite/Vue
    "http://127.0.0.1:5500",    # VS Code Live Server
    "*",                        # Hammasiga ruxsat berish uchun (faqat test rejimida)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
insonlar = [
    {
        "id": 1,
        "ism": "Ali",
        "yosh": 30,
        "kasb": "dasturchi",
        "manzil": "Toshkent",
        "rasm_url": "https://www.vecteezy.com/free-photos/professional-woman"
    },
    {
        "id": 2,
        "ism": "Vali",
        "yosh": 25,
        "kasb": "dizayner",
        "manzil": "Samarqand",
        "rasm_url": "https://www.freepik.com/free-photos-vectors/man-portrait"
    },
    {
        "id": 3,
        "ism": "Gulnora",
        "yosh": 28,
        "kasb": "o'qituvchi",
        "manzil": "Buxoro",
        "rasm_url": "https://www.freepik.com/free-photos-vectors/woman"
    },
    {
        "id": 4,
        "ism": "Diyor",
        "yosh": 35,
        "kasb": "tadbirkor",
        "manzil": "Andijon",
        "rasm_url": "https://www.freepik.com/free-photos-vectors/man-portrait"
    },
    {
        "id": 5,
        "ism": "Nodira",
        "yosh": 22,
        "kasb": "talaba",
        "manzil": "Namangan",
        "rasm_url": "https://www.freepik.com/free-photos-vectors/man-portrait"
    }
]

class InsonModel(BaseModel):
    ism: str
    yosh: int
    kasb: str
    manzil: str
    rasm_url: str

@app.get("/items")
def all_items():
    return insonlar

@app.post("/items/add")
def add_item(item: InsonModel):
    yangi_id = len(insonlar) + 1
    yangi_inson = {
        "id": yangi_id,
        "ism": item.ism,
        "yosh": item.yosh,
        "kasb": item.kasb,
        "manzil": item.manzil,
        "rasm_url": item.rasm_url
    }
    insonlar.append(yangi_inson)
    return {"message": "Muvaffaqiyatli qo'shildi", "data": yangi_inson}