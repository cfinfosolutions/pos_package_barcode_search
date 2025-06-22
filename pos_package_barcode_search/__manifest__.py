# -*- coding: utf-8 -*-
#################################################################################
# Author      : CFIS (<https://www.cfis.store/>)
# Copyright(c): 2017-Present CFIS.
# All Rights Reserved.
#
#
#
# This program is copyright property of the author mentioned above.
# You can`t redistribute it and/or modify it.
#
#
# You should have received a copy of the License along with this program.
# If not, see <https://www.cfis.store/>
#################################################################################

{
    "name": "POS Product Package Barcode Search |  Search Product Package Barcode in POS |  POS Product Package Barcode",
    "summary": "This module enables users to add Product Package Barcodes to products, allowing POS users to search for products by their Product Package Barcodes.",
    "version": "18.0",
    "description": """
        This module enables users to add Product Package Barcodes to products, allowing POS users to search for products by their Product Package Barcodes.
        POS Product Package Barcode Search
        Search Product Package Barcode in POS
        POS Product Package Barcode
    """,    
    "author": "CFIS",
    "maintainer": "CFIS",
    "license" :  "Other proprietary",
    "website": "https://www.cfis.store",
    "images": ["images/pos_package_barcode_search.png"],
    "category": "Point of Sale",
    "depends": [
        "base",
        "point_of_sale"
    ],
    "data": [

    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "/pos_package_barcode_search/static/src/js/*.*",
        ],
    },
    "installable": True,
    "application": True,
    "price"                :  35,
    "currency"             :  "EUR",
}
