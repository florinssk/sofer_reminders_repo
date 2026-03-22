from homeassistant.components.sensor import SensorEntity
from datetime import datetime
import logging

_LOGGER = logging.getLogger(__name__)

from .const import DOMAIN, FIELDS

async def async_setup_entry(hass, entry, async_add_entities):
    """Setează senzorii."""
    sensors = []
    for field in FIELDS:
        exp_date = entry.data.get(field["id"])
        sensors.append(SoferDocumentSensor(field["name"], exp_date, field["icon"], field["id"]))
    
    async_add_entities(sensors)

class SoferDocumentSensor(SensorEntity):
    def __init__(self, name, exp_date, icon, unique_id):
        self._name = name
        self._exp_date = str(exp_date).strip()
        self._icon = icon
        self._unique_id = unique_id

    @property
    def name(self): return self._name

    @property
    def unique_id(self): return f"sofer_{self._unique_id}"

    @property
    def icon(self): return self._icon

    @property
    def native_value(self):
        """Calculează zilele rămase din formatul ZZ.LL.AAAA"""
        try:
            # Acum codul caută formatul Zi.Lună.An (ex: 20.05.2026)
            d1 = datetime.strptime(self._exp_date, "%d.%m.%Y")
            d2 = datetime.now()
            zile = (d1 - d2).days + 1
            return zile if zile > 0 else 0
        except Exception as e:
            _LOGGER.error("Eroare data pentru %s: %s", self._name, e)
            return "Format gresit (Ex: 25.12.2026)"

    @property
    def native_unit_of_measurement(self):
        return "zile"

    @property
    def extra_state_attributes(self):
        return {"data_expirare": self._exp_date}