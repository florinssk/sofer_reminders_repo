import voluptuous as vol
from homeassistant import config_entries
from .const import DOMAIN, FIELDS

class SoferRemindersConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Configurare prin interfață."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="Documente Șofer", data=user_input)

        # Formularul cu datele de expirare
        data_schema = vol.Schema({
            vol.Required(f["id"]): str for f in FIELDS
        })

        return self.async_show_form(step_id="user", data_schema=data_schema)