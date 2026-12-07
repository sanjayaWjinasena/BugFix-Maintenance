from odoo import api, fields, models

# Numbering of maintenance requests (Clear-DB "MNT code gen"). The sequences
# (MNT/%(year)s/, one per company) ship in BugFix-Studio-Misc.
MNT_SEQUENCE = "mnt.req.seq"


class MaintenanceRequest(models.Model):
    _inherit = "maintenance.request"

    # Clear-DB's Studio automation wrote the number into `name` (the request's
    # Subject) on every save, renumbering the request and wiping the subject.
    # Here the number goes into its own field, once, when the request is created.
    reference = fields.Char(readonly=True, copy=False, index="trigram")

    @api.model_create_multi
    def create(self, vals_list):
        sequences = self.env["ir.sequence"]
        for vals in vals_list:
            if not vals.get("reference"):
                company = vals.get("company_id") or self.env.company.id
                vals["reference"] = (
                    sequences.with_company(company).next_by_code(MNT_SEQUENCE) or False
                )
        return super().create(vals_list)

    diagnosis_details = fields.Text()
    float_field_hmeW9 = fields.Float(string="New Decimal")
    integer_field_1Zbhs = fields.Integer(string="New Integer")
    journal_type_1 = fields.Many2one(
        "journal_types", string="Journal Type", readonly=True
    )
    maintenance_request___stock_picking_count = fields.Integer(
        string="Maintenance Request # count", store=False
    )
    many2one_field_THFu6__x_material_request_count = fields.Integer(
        string="MR", store=False
    )
