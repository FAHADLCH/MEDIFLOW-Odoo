from odoo import api, fields, models


class MediflowIcd10(models.Model):
    """Catálogo CIE-10. Una fila por código y especialidad (la especialidad es
    opcional), para poder importar el Excel de cada clínica tal como viene."""

    _name = "mediflow.icd10"
    _description = "ICD-10 Code"
    _order = "code, specialty_id"
    _rec_names_search = ["code", "name"]

    code = fields.Char(string="Code", required=True, index=True)
    name = fields.Char(string="Description", required=True)
    specialty_id = fields.Many2one("mediflow.specialty", string="Specialty", index=True)
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ("code_specialty_uniq", "unique(code, specialty_id)",
         "Este código CIE-10 ya existe para esa especialidad."),
    ]

    @api.depends("code", "name", "specialty_id")
    def _compute_display_name(self):
        for rec in self:
            label = "[%s] %s" % (rec.code, rec.name)
            if rec.specialty_id:
                label += " — %s" % rec.specialty_id.name
            rec.display_name = label