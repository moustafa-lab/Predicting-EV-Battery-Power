from pydantic import BaseModel, ConfigDict, Field

def feature(training_name, default=..., **limits):
    return Field(default, serialization_alias=training_name, **limits)

class TripSample(BaseModel):
    model_config = ConfigDict(extra='forbid', allow_inf_nan=False)

    velocity: float = feature("Velocity [km/h]", ge=0, le=250)
    elevation: float = feature("Elevation [m]", ge=-500, le=9000)
    throttle: float = feature("Throttle [%]", ge=0, le=100)
    motor_torque: float = feature("Motor Torque [Nm]", ge=-500, le=500)
    acceleration: float = feature("Longitudinal Acceleration [m/s^2]", ge=-15, le=15)
    regen_signal: float = feature("Regenerative Braking Signal ")  # keep the space

    battery_temp: float = feature("Battery Temperature [°C]", ge=-40, le=80)
    max_battery_temp: float = feature("max. Battery Temperature [°C]", ge=-40, le=80)
    ambient_temp: float = feature("Ambient Temperature [°C]", ge=-40, le=60)
    cabin_temp: float = feature("Cabin Temperature Sensor [°C]", ge=-40, le=80)

    heating_power_can: float = feature("Heating Power CAN [kW]", ge=0)
    requested_heating_power: float = feature("Requested Heating Power [W]", ge=0)
    aircon_power: float = feature("AirCon Power [kW]", ge=0)
    heater_signal: float = feature("Heater Signal")
    heat_exchanger_temp: float = feature("Heat Exchanger Temperature [°C]")

    heating_power_lin: float | None = feature("Heating Power LIN [W]", None)
    heater_voltage: float | None = feature("Heater Voltage [V]", None)
    heater_current: float | None = feature("Heater Current [A]", None)
    coolant_temp_heatercore: float | None = feature("Coolant Temperature Heatercore [°C]", None)
    requested_coolant_temp: float | None = feature("Requested Coolant Temperature [°C]", None)
    coolant_temp_inlet: float | None = feature("Coolant Temperature Inlet [°C]", None)