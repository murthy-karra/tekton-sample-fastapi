# Temperature Conversion API

A FastAPI application that provides endpoints for converting temperatures between Celsius and Fahrenheit.

## Features

- Convert Celsius to Fahrenheit
- Convert Fahrenheit to Celsius
- RESTful API with automatic documentation
- Comprehensive unit tests
- Docker containerization
- Health check endpoint

## API Endpoints

- `GET /` - Root endpoint with API information
- `POST /celsius-to-fahrenheit` - Convert Celsius to Fahrenheit
- `POST /fahrenheit-to-celsius` - Convert Fahrenheit to Celsius
- `GET /health` - Health check endpoint
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /redoc` - Alternative API documentation (ReDoc)

## Installation

### Local Development

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`

### Running Tests

Run all tests:
```bash
pytest test_app.py -v
```

Run tests with coverage:
```bash
pytest test_app.py --cov=app --cov-report=html
```

## Docker

### Build the Docker image

```bash
docker build -t temperature-converter:latest .
```

### Run the container

```bash
docker run -d -p 8000:8000 --name temp-converter temperature-converter:latest
```

### Using Docker Compose

```bash
# Build and start the container
docker-compose up -d

# Stop the container
docker-compose down

# View logs
docker-compose logs -f
```

## Usage Examples

### Convert Celsius to Fahrenheit

```bash
curl -X POST "http://localhost:8000/celsius-to-fahrenheit" \
     -H "Content-Type: application/json" \
     -d '{"value": 25}'
```

Response:
```json
{
  "original_value": 25,
  "original_unit": "Celsius",
  "converted_value": 77.0,
  "converted_unit": "Fahrenheit",
  "formula": "(25°C × 9/5) + 32 = 77.0°F"
}
```

### Convert Fahrenheit to Celsius

```bash
curl -X POST "http://localhost:8000/fahrenheit-to-celsius" \
     -H "Content-Type: application/json" \
     -d '{"value": 98.6}'
```

Response:
```json
{
  "original_value": 98.6,
  "original_unit": "Fahrenheit",
  "converted_value": 37.0,
  "converted_unit": "Celsius",
  "formula": "(98.6°F - 32) × 5/9 = 37.0°C"
}
```

## Project Structure

```
.
├── app.py                 # Main FastAPI application
├── test_app.py           # Unit tests
├── requirements.txt      # Python dependencies
├── Dockerfile           # Docker configuration
├── docker-compose.yml   # Docker Compose configuration
├── .dockerignore        # Docker ignore file
└── README.md           # This file
```

## Requirements

- Python 3.11+
- FastAPI
- Uvicorn
- Pytest (for testing)
- Docker (optional, for containerization)

## License

MIT License
