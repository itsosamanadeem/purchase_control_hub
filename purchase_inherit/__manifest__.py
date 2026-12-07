# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    "name": "Purchase Control Hub",
    "version": "19.0.1.1.1",
    "category": "Purchases",
    "sequence": -100,
    "summary": """
            Purchase Control Hub
            ====================

            Purchase Control Hub extends Odoo purchasing with stronger governance across
            purchase requests, approvals, budgets, serial tracking, and master data.

            Key Features
            ------------

            * Department-based purchase request approval flow
            * Multi-step purchase order approval chain
            * Budget restrict, warning, and allow rules
            * Automatic analytic distribution from department settings
            * Vendor-wise purchase order creation from approved request lines
            * Department manager activity notifications and review actions
            * XLSX serial import for stock operations
            * Auto-generated vendor and product codes
            * Product asset tag and warranty fields

            Main Benefits
            -------------

            * Standardize procurement approvals across departments
            * Prevent overspending with configurable budget checks
            * Reduce manual analytic coding on purchase lines
            * Speed up inbound operations with serial import
            * Improve traceability for products, vendors, and purchase documents
        
    
    """,
    "website": "https://www.multinet.com.pk",
    "author": "Osama Nadeem",
    "maintainer": "Muhammad Osama Nadeem",
    "support": "osama.nadeem@multinet.com.pk",
    "depends": [
        "purchase",
        "mail",
        "account_budget",
        "base",
        "web",
        "hr",
        "approvals",
        "approvals_purchase",
        "ml_approval",
        "account",
        "fw_account_reports",
        "analytic",
        "product",
        "repair",
        "gatepass_slip",
        "crm",
    ],
    "data": [
        "security/groups.xml",
        "security/rules.xml",
        "security/ir.model.access.csv",
        "data/partner_sequence.xml",
        "data/product_sequence.xml",
        "data/purchase_rfq_sequence.xml",
        "data/crm_customer_sync.xml",
        "views/crm_customer_sync.xml",
        "views/warrenty.xml",
        "views/product_product.xml",
        "views/budget_analytic.xml",
        "views/hr_department.xml",
        "views/approval_product_line.xml",
        "views/approvals_menu_rename.xml",
        "views/purchase_order_line_views.xml",
        "views/purchase.xml",
        "views/purchase_order_report.xml",
        "views/repair_order.xml",
        "views/stock_picking.xml",
        "views/stock_move_line.xml",
        "views/res_partner.xml",
        "views/account_tax.xml",
        "wizard/budget_wizard.xml",
        "wizard/budget_line_filter_wizard.xml",
        "wizard/city_warning_wizard.xml",
        "wizard/stock_serial_import_wizard.xml",
        "wizard/account_payment_register_wizard.xml",
        "views/account_payment_tax.xml",
        "report/payment_advice.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "purchase_inherit/static/src/js/*",
            "purchase_inherit/static/src/scss/*",
            "purchase_inherit/static/src/xml/*",
        ],
    },
    "images": [
        "static/description/cover.png",
        "static/description/screenshots/ss1.png",
        "static/description/screenshots/ss2.png",
        "static/description/screenshots/ss3.png",
        "static/description/screenshots/ss4.png",
        "static/description/screenshots/ss5.png",
        "static/description/screenshots/ss6.png",
        "static/description/screenshots/ss7.png",
        "static/description/screenshots/ss8.png",
        "static/description/screenshots/ss9.png",
        "static/description/screenshots/ss11.png",
        "static/description/screenshots/ss12.png",
        "static/description/screenshots/ss13.png",
    ],
    "license": "LGPL-3",
    "installable": True,
    "auto_install": True,
    "application": True,
    'price': 89.99,
    'currency': 'USD',
}
