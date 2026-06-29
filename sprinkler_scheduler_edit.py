from appdaemon.plugins.hass import Hass

HA_URL = "http://xxx.xxx.xxx.xxx:8123"
ACCESS_TOKEN: "<Your access token>"
HEADERS = {
  "Authorization": f"Bearer {ACCESS_TOKEN}",
  "Content-Type": "application/json",
}
IDENTIFIER = "berieselung"

class SprinklerSchedulerEdit(Hass):
  
  def initialize(self):
    self.listen_event(self.disable_schedules, "DISABLE_SPRINKLER_SCHEDULES")
    self.listen_event(self.enable_schedules, "ENABLE_SPRINKLER_SCHEDULES")

  def get_schedules(self):

    
