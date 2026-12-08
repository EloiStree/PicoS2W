from text_images_store_128x64 import TextImagesStore128x64


class DisplayAtStartAndWifiConnected:
    def __init__(self, ssd1306):
        # ssd1306 is an IntegerActionToSSD1306, or None when no screen is connected.
        self.screen = ssd1306

    def show_start_image(self):
        if self.screen is None:
            return
        self.screen.set_screen_from_text_image(TextImagesStore128x64().image_godot)

    def show_wifi_retry(self):
        self._show_lines(["Wi-Fi unavailable", "Retrying..."])

    def show_wifi_connected(self, ssid, ip, mdns_hostname, port_bytes, port_text):
        lines = ["Wi-Fi: " + str(ssid), "IP: " + str(ip)]
        if mdns_hostname:
            lines.append(str(mdns_hostname) + ".local")
        lines.append("UDP bytes: " + str(port_bytes))
        lines.append("UDP text:  " + str(port_text))
        self._show_lines(lines)

    def _show_lines(self, lines):
        if self.screen is None:
            return
        self.screen.set_screen_to_text_with_line_return("\n".join(lines))
