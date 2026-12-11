from models import Satellite

satellite = Satellite(
    satellite_id="SAT-001",
    name="Explorer-1",
    status="ACTIVE",
    launch_date="2026-06-15"
)

print(satellite)
print(satellite.satellite_id)
print(satellite.name)