
def calculate_electricity(power_kw, execution_hours):
    """
    Calculate electricity consumption in kWh.
    """
    if power_kw < 0 or execution_hours < 0:
        raise ValueError("Power and execution time cannot be negative.")

    electricity = power_kw * execution_hours
    return electricity

def calculate_carbon(electricity_kwh, grid_intensity):
    """
    Calculate estimated carbon emissions in kg CO2.
    """
    if electricity_kwh < 0 or grid_intensity < 0:
        raise ValueError("Inputs cannot be negative.")

    carbon = electricity_kwh * grid_intensity
    return carbon

def calculate_water(electricity_kwh, water_intensity):
    """
    Calculate estimated water consumption in litres.
    """
    if electricity_kwh < 0 or water_intensity < 0:
        raise ValueError("Inputs cannot be negative.")

    water = electricity_kwh * water_intensity
    return water

def calculate_environmental_impact(
    power_kw,
    execution_hours,
    grid_intensity,
    water_intensity
):
    """
    Calculate electricity, carbon and water footprint.
    """

    electricity = calculate_electricity(
        power_kw, execution_hours
    )

    carbon = calculate_carbon(
        electricity, grid_intensity
    )

    water = calculate_water(
        electricity, water_intensity
    )

    return {
        "electricity_kwh": electricity,
        "carbon_kg": carbon,
        "water_litres": water
    }