"""Light platform for Lamp Controller."""

import logging

from homeassistant.components.light import (
    ATTR_BRIGHTNESS,
    ColorMode,
    LightEntity,
)
from homeassistant.helpers.restore_state import RestoreEntity
from homeassistant.core import Event, HomeAssistant
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers import label_registry as lr
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.event import async_track_state_change_event
from homeassistant.helpers.typing import ConfigType, DiscoveryInfoType

from . import DOMAIN


_LOGGER = logging.getLogger(__name__)


async def async_setup_platform(
    hass: HomeAssistant,
    config: ConfigType,
    async_add_entities: AddEntitiesCallback,
    discovery_info: DiscoveryInfoType | None = None,
) -> None:
    """Set up Lamp Controller lights."""

    lamp_config = hass.data.get(DOMAIN, {})
    lamps = lamp_config.get("lampen", {})

    entities = []

    for lamp_id, lamp in lamps.items():
        entities.append(
            LampControllerLight(
                hass=hass,
                lamp_id=lamp_id,
                config=lamp,
            )
        )

    async_add_entities(entities)


class LampControllerLight(RestoreEntity, LightEntity):
    """Representation of a Lamp Controller light."""

    def __init__(
        self,
        hass: HomeAssistant,
        lamp_id: str,
        config: dict,
    ) -> None:
        """Initialize the light."""

        self.hass = hass
        self._lamp_id = lamp_id
        self._config = config

        self._attr_name = f"{config['naam']} - KaKu controller"
        self._attr_unique_id = f"lamp_controller_{lamp_id}"
        self._attr_is_on = False

        if config.get("dimbaar", False):
            self._attr_supported_color_modes = {ColorMode.BRIGHTNESS}
            self._attr_color_mode = ColorMode.BRIGHTNESS
            self._attr_brightness = 255
        else:
            self._attr_supported_color_modes = {ColorMode.ONOFF}
            self._attr_color_mode = ColorMode.ONOFF

        rflink_entities = config.get("rflink", [])

        if isinstance(rflink_entities, str):
            rflink_entities = [rflink_entities]

        self._rflink_entities = rflink_entities

        self._ics2000 = config.get("ics2000")

    async def async_added_to_hass(self) -> None:
        """Register listeners and restore the last known status."""

        await super().async_added_to_hass()

        # Restore the last controller state after a Home Assistant restart.
        last_state = await self.async_get_last_state()

        if last_state is not None:
            if last_state.state == "on":
                self._attr_is_on = True
            elif last_state.state == "off":
                self._attr_is_on = False

        # Listen to every RFLink entity belonging to this lamp.
        if self._rflink_entities:
            self.async_on_remove(
                async_track_state_change_event(
                    self.hass,
                    self._rflink_entities,
                    self._async_rflink_state_changed,
                )
            )

        # Listen to the ICS-2000 entity as well.
        if self._ics2000:
            self.async_on_remove(
                async_track_state_change_event(
                    self.hass,
                    [self._ics2000],
                    self._async_ics2000_state_changed,
                )
            )

        self.async_write_ha_state()

        # Add RFLink aliases and KaKu label to the entity registry.
        registry = er.async_get(self.hass)
        label_registry = lr.async_get(self.hass)

        entity_entry = registry.async_get(self.entity_id)

        if entity_entry is not None:
            aliases = set(entity_entry.aliases)

            for rflink_entity in self._rflink_entities:
                aliases.add(rflink_entity)

            labels = set(entity_entry.labels)

            label_entry = label_registry.async_get_label_by_name(
                "kaku-controller"
            )

            if label_entry is not None:
                labels.add(label_entry.label_id)

            registry.async_update_entity(
                self.entity_id,
                aliases=aliases,
                labels=labels,
            )

    async def _async_rflink_state_changed(self, event: Event) -> None:
        """Handle a state change from any configured RFLink entity."""

        new_state = event.data.get("new_state")

        if new_state is None:
            return

        if new_state.state == "on":
            self._attr_is_on = True

        elif new_state.state == "off":
            self._attr_is_on = False

        else:
            return

        _LOGGER.debug(
            "Lamp Controller '%s': RFLink %s -> %s",
            self._lamp_id,
            new_state.entity_id,
            new_state.state,
        )

        self.async_write_ha_state()

    async def _async_ics2000_state_changed(self, event) -> None:
        """Handle a state change from the ICS-2000 entity."""

        new_state = event.data.get("new_state")

        if new_state is None:
            return

        if new_state.state == "on":
            self._attr_is_on = True

        elif new_state.state == "off":
            self._attr_is_on = False

        else:
            return

        _LOGGER.debug(
            "Lamp Controller '%s': ICS-2000 -> %s",
            self._lamp_id,
            new_state.state,
        )

        self.async_write_ha_state()

    @property
    def is_on(self) -> bool:
        """Return whether the light is on."""

        return self._attr_is_on

    async def async_turn_on(self, **kwargs) -> None:
        """Turn the light on."""

        if self._ics2000:
            service_data = {
                "entity_id": self._ics2000,
            }

            if ATTR_BRIGHTNESS in kwargs:
                service_data[ATTR_BRIGHTNESS] = kwargs[ATTR_BRIGHTNESS]

            await self.hass.services.async_call(
                "light",
                "turn_on",
                service_data,
                blocking=True,
            )

        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs) -> None:
        """Turn the light off."""

        if self._ics2000:
            await self.hass.services.async_call(
                "light",
                "turn_off",
                {
                    "entity_id": self._ics2000,
                },
                blocking=True,
            )

        self._attr_is_on = False
        self.async_write_ha_state()

    async def async_set_brightness(self, brightness: int) -> None:
        """Set the brightness."""

        if not self._config.get("dimbaar", False):
            return

        if self._ics2000:
            await self.hass.services.async_call(
                "light",
                "turn_on",
                {
                    "entity_id": self._ics2000,
                    "brightness": brightness,
                },
                blocking=True,
            )

        self._attr_brightness = brightness
        self._attr_is_on = brightness > 0

        self.async_write_ha_state()