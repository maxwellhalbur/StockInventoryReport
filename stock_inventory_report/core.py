"""Export plugin that summarizes stock"""


from plugin import InvenTreePlugin

from plugin.mixins import LocateMixin

from . import PLUGIN_VERSION


class StockInventoryReport(LocateMixin, InvenTreePlugin):

    """StockInventoryReport - custom InvenTree plugin."""

    # Plugin metadata
    TITLE = "Stock Inventory Report"
    NAME = "StockInventoryReport"
    SLUG = "stock-inventory-report"
    DESCRIPTION = "Export plugin that summarizes stock"
    VERSION = PLUGIN_VERSION

    # Additional project information
    AUTHOR = "Maxwell Halbur"
    WEBSITE = "https://github.com/maxwellhalbur/StockInventoryReport"
    LICENSE = "MIT"

    # Optionally specify supported InvenTree versions
    # MIN_VERSION = '0.18.0'
    # MAX_VERSION = '2.0.0'

    
    
    
    
    
    
    
    # Perform custom locate operations (from LocateMixin)
    # Ref: https://docs.inventree.org/en/latest/plugins/mixins/locate/
    def locate_stock_item(self, item_id: int):
        """Attempt to locate a particular StockItem."""
        ...

    def locate_stock_location(self, location_id: int):
        """Attempt to locate a particular StockLocation."""
        ...
    
    
    
    
