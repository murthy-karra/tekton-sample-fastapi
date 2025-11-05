"""
FastAPI Temperature Conversion API
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Temperature Conversion API",
    description="API for converting between Celsius and Fahrenheit",
    version="1.0.0"
)


class TemperatureRequest(BaseModel):
    """Request model for temperature conversion"""
    value: float
    unit: Optional[str] = None


class TemperatureResponse(BaseModel):
    """Response model for temperature conversion"""
    original_value: float
    original_unit: str
    converted_value: float
    converted_unit: str
    formula: str


def celsius_to_fahrenheit(celsius: float) -> float:
    """
    Convert Celsius to Fahrenheit
    Formula: F = (C × 9/5) + 32
    """
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """
    Convert Fahrenheit to Celsius
    Formula: C = (F - 32) × 5/9
    """
    return (fahrenheit - 32) * 5/9


@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Temperature Conversion API",
        "endpoints": {
            "/celsius-to-fahrenheit": "Convert Celsius to Fahrenheit",
            "/fahrenheit-to-celsius": "Convert Fahrenheit to Celsius",
            "/docs": "API documentation"
        }
    }


@app.post("/celsius-to-fahrenheit", response_model=TemperatureResponse)
async def convert_celsius_to_fahrenheit(temperature: TemperatureRequest):
    """
    Convert temperature from Celsius to Fahrenheit
    
    Args:
        temperature: TemperatureRequest with value in Celsius
    
    Returns:
        TemperatureResponse with converted value in Fahrenheit
    """
    try:
        fahrenheit = celsius_to_fahrenheit(temperature.value)
        return TemperatureResponse(
            original_value=temperature.value,
            original_unit="Celsius",
            converted_value=round(fahrenheit, 2),
            converted_unit="Fahrenheit",
            formula=f"({temperature.value}°C × 9/5) + 32 = {round(fahrenheit, 2)}°F"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/fahrenheit-to-celsius", response_model=TemperatureResponse)
async def convert_fahrenheit_to_celsius(temperature: TemperatureRequest):
    """
    Convert temperature from Fahrenheit to Celsius
    
    Args:
        temperature: TemperatureRequest with value in Fahrenheit
    
    Returns:
        TemperatureResponse with converted value in Celsius
    """
    try:
        celsius = fahrenheit_to_celsius(temperature.value)
        return TemperatureResponse(
            original_value=temperature.value,
            original_unit="Fahrenheit",
            converted_value=round(celsius, 2),
            converted_unit="Celsius",
            formula=f"({temperature.value}°F - 32) × 5/9 = {round(celsius, 2)}°C"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
