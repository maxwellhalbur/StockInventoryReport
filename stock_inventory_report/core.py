"""Export plugin that summarizes stock"""


from collections import OrderedDict
from decimal import Decimal

from plugin import InvenTreePlugin
from plugin.mixins import ReportMixin, DataExportMixin
from stock.models import StockItem

from . import PLUGIN_VERSION


class StockInventoryReport(ReportMixin, DataExportMixin, InvenTreePlugin):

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

    #########################################

    def supports_export(self, model_class, user, *args, **kwargs) -> bool:
        """Only offer this exporter for StockItem exports."""
        return model_class == StockItem

    def update_headers(self, headers: OrderedDict, context: dict, **kwargs) -> OrderedDict:
        """Add a column for the item's max price value."""
        return OrderedDict([
            ('ipn', 'IPN'),
            ('description', 'Description'),
            ('quantity', 'Quantity'),
            ('max_price', 'Max Price'),
            ('location_name', 'Location'),
        ])

    def export_data(self, queryset, serializer_class, headers, context, output, serializer_context=None, **kwargs):
        """Export only IPN, Description, Quantity, Max Price + a totals row."""
        rows = []
        total_value = Decimal('0')
        no_price_count = 0
        no_location_count = 0

        for item in queryset:
            part = item.part
            # max_price = part.pricing.overall_max if part.pricing else None
            max_price = part.pricing if part.pricing else None
            # price_amount = Decimal(str(max_price.amount)) if max_price is not None else None
            price_amount = Decimal(str(max_price)) if max_price is not None else None
            location = item.location.name if item.location is not None else None

            rows.append({
                'ipn': part.IPN,
                'description': part.description,
                'quantity': item.quantity,
                'max_price': price_amount if price_amount is not None else '',
                'location_name': location if location is not None else '',
            })

            if price_amount is not None:
                total_value += price_amount * Decimal(str(item.quantity))
            else:
                no_price_count += 1

            if location is None or location == "Reject/Failure":
                no_location_count += 1

        total_value = round(total_value, 2)
        total_value = '${:,.2f}'.format(total_value)

        # Totals row at the bottom
        rows.append({
            'ipn': '',
            'description': '',
            'quantity': '',
            'max_price': '',
            'location_name': '',
        })
        rows.append({
            'ipn': '',
            'description': 'TOTAL INVENTORY VALUE',
            'quantity': total_value,
            'max_price': '',
        })
        rows.append({
            'ipn': '',
            'description': 'ITEMS WITHOUT PRICE',
            'quantity': no_price_count,
            'max_price': '',
        })
        rows.append({
            'ipn': '',
            'description': 'ITEMS WITH NO REAL LOCATION',
            'quantity': no_location_count,
            'max_price': '',
            'location_name': '',
        })

        return rows
    
    
