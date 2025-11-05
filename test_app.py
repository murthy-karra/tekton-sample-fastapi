"""
Unit tests for Temperature Conversion API
"""
import pytest
from fastapi.testclient import TestClient
from app import app, celsius_to_fahrenheit, fahrenheit_to_celsius

client = TestClient(app)


class TestConversionFunctions:
    """Test the core conversion functions"""
    
    def test_celsius_to_fahrenheit_freezing(self):
        """Test conversion at water freezing point"""
        assert celsius_to_fahrenheit(0) == 32
    
    def test_celsius_to_fahrenheit_boiling(self):
        """Test conversion at water boiling point"""
        assert celsius_to_fahrenheit(100) == 212
    
    def test_celsius_to_fahrenheit_body_temp(self):
        """Test conversion at normal body temperature"""
        assert pytest.approx(celsius_to_fahrenheit(37), 0.1) == 98.6
    
    def test_celsius_to_fahrenheit_negative(self):
        """Test conversion with negative temperature"""
        assert celsius_to_fahrenheit(-40) == -40  # -40°C = -40°F
    
    def test_fahrenheit_to_celsius_freezing(self):
        """Test conversion at water freezing point"""
        assert fahrenheit_to_celsius(32) == 0
    
    def test_fahrenheit_to_celsius_boiling(self):
        """Test conversion at water boiling point"""
        assert fahrenheit_to_celsius(212) == 100
    
    def test_fahrenheit_to_celsius_body_temp(self):
        """Test conversion at normal body temperature"""
        assert pytest.approx(fahrenheit_to_celsius(98.6), 0.1) == 37
    
    def test_fahrenheit_to_celsius_negative(self):
        """Test conversion with negative temperature"""
        assert fahrenheit_to_celsius(-40) == -40  # -40°F = -40°C
    
    def test_round_trip_celsius(self):
        """Test that converting C->F->C returns original value"""
        original = 25
        fahrenheit = celsius_to_fahrenheit(original)
        back_to_celsius = fahrenheit_to_celsius(fahrenheit)
        assert pytest.approx(back_to_celsius, 0.001) == original
    
    def test_round_trip_fahrenheit(self):
        """Test that converting F->C->F returns original value"""
        original = 77
        celsius = fahrenheit_to_celsius(original)
        back_to_fahrenheit = celsius_to_fahrenheit(celsius)
        assert pytest.approx(back_to_fahrenheit, 0.001) == original


class TestAPI:
    """Test the FastAPI endpoints"""
    
    def test_root_endpoint(self):
        """Test the root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "endpoints" in data
    
    def test_health_check(self):
        """Test the health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}
    
    def test_celsius_to_fahrenheit_endpoint(self):
        """Test the Celsius to Fahrenheit conversion endpoint"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={"value": 0}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["original_value"] == 0
        assert data["original_unit"] == "Celsius"
        assert data["converted_value"] == 32
        assert data["converted_unit"] == "Fahrenheit"
        assert "formula" in data
    
    def test_fahrenheit_to_celsius_endpoint(self):
        """Test the Fahrenheit to Celsius conversion endpoint"""
        response = client.post(
            "/fahrenheit-to-celsius",
            json={"value": 32}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["original_value"] == 32
        assert data["original_unit"] == "Fahrenheit"
        assert data["converted_value"] == 0
        assert data["converted_unit"] == "Celsius"
        assert "formula" in data
    
    def test_celsius_to_fahrenheit_decimal(self):
        """Test Celsius to Fahrenheit with decimal value"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={"value": 36.5}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["converted_value"] == 97.7
    
    def test_fahrenheit_to_celsius_decimal(self):
        """Test Fahrenheit to Celsius with decimal value"""
        response = client.post(
            "/fahrenheit-to-celsius",
            json={"value": 98.6}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["converted_value"] == 37.0
    
    def test_celsius_to_fahrenheit_large_number(self):
        """Test with large temperature value"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={"value": 1000}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["converted_value"] == 1832
    
    def test_fahrenheit_to_celsius_large_number(self):
        """Test with large temperature value"""
        response = client.post(
            "/fahrenheit-to-celsius",
            json={"value": 1000}
        )
        assert response.status_code == 200
        data = response.json()
        assert pytest.approx(data["converted_value"], 0.01) == 537.78
    
    def test_invalid_request_missing_value(self):
        """Test with missing value in request"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={}
        )
        assert response.status_code == 422  # Unprocessable Entity
    
    def test_invalid_request_wrong_type(self):
        """Test with wrong data type"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={"value": "not_a_number"}
        )
        assert response.status_code == 422  # Unprocessable Entity
    
    def test_optional_unit_field(self):
        """Test that optional unit field doesn't affect response"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={"value": 25, "unit": "C"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["converted_value"] == 77


class TestEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_absolute_zero_celsius(self):
        """Test conversion at absolute zero from Celsius"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={"value": -273.15}
        )
        assert response.status_code == 200
        data = response.json()
        assert pytest.approx(data["converted_value"], 0.01) == -459.67
    
    def test_absolute_zero_fahrenheit(self):
        """Test conversion at absolute zero from Fahrenheit"""
        response = client.post(
            "/fahrenheit-to-celsius",
            json={"value": -459.67}
        )
        assert response.status_code == 200
        data = response.json()
        assert pytest.approx(data["converted_value"], 0.01) == -273.15
    
    def test_zero_value(self):
        """Test with zero value"""
        response = client.post(
            "/celsius-to-fahrenheit",
            json={"value": 0}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["converted_value"] == 32
    
    def test_negative_values(self):
        """Test with various negative values"""
        test_cases = [
            (-10, 14),
            (-20, -4),
            (-30, -22)
        ]
        for celsius, expected_fahrenheit in test_cases:
            response = client.post(
                "/celsius-to-fahrenheit",
                json={"value": celsius}
            )
            assert response.status_code == 200
            data = response.json()
            assert data["converted_value"] == expected_fahrenheit


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
