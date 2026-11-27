
from tkintermapview import TkinterMapView


class MapView:

    def __init__(self, parent):
        self.map_widget = TkinterMapView(
            parent,
            corner_radius=20
        )

        self.map_widget.pack(
            fill="both",
            expand=True
        )

        self.map_widget.set_tile_server(
            "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
            max_zoom=19
        )

        self.map_widget.set_position(55.7558, 37.6173)
        self.map_widget.set_zoom(10)

        self.marker = None

    def show_cell(self, cell, location):

        self.clear()

        self.map_widget.set_position(
            location.latitude,
            location.longitude
        )

        self.map_widget.set_zoom(16)

        self.marker = self.map_widget.set_marker(
            location.latitude,
            location.longitude,
            text=f"CID: {cell.cid}",
            marker_color_circle="#FFB6D9",
            marker_color_outside="#D63384",
            text_color="#C2185B"
        )

    def clear(self):

        if self.marker is not None:
            self.marker.delete()
            self.marker = None
