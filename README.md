# StockInventoryReport

An export plugin for Inventree that summarizes stock into fewer categories for easier understanding. The columns that exist with this report are IPN, Description, Quantity, Max Price, & Location. 

Also includes at the bottom of the report a total inventory value based on Max Price x Quantity per stock item, as well as the number of stock items without a price or real location.

## Installation

### InvenTree Plugin Manager

To install via the Inventree GUI, navigate to the Install Plugin section and enter the following: 
#### Package Name:

```bash
inventree-stock-inventory-report
```

#### Source URL:

```bash
https://github.com/maxwellhalbur/StockInventoryReport
```

This should install the plugin, and activating it and restarting the server should allow it to be used.

### Command Line 

To install manually via the command line, run the following command:

```bash
pip install inventree-stock-inventory-report
```

## Usage

When exporting Stock Items data, select the option under Export Plugin labeled 'Stock Inventory Report' to generate this new inventory report. The images below display this process:

<img src=images/inventree_data_export_1.png alt='Stock Items table'>

<img src=images/inventree_data_export_2.png alt='Export data button'>

<img src=images/inventree_data_export_3.png alt='Selecting Stock Inventory Report for Export Plugin in the Export Data pop-up'>

Applied table filters will apply to the data export. Exporting for a specific location also works by selecting a Stock Location and exporting the Stock Items the same way as described above. 

