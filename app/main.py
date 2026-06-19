from fastapi import FastAPI
from app.domain.gpio.presentation.GpioController import router as gpio_router

app = FastAPI()

app.include_router(gpio_router, prefix="/gpio", tags=["gpio"])

