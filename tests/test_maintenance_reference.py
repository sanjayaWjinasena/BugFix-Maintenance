"""MNT reference number on maintenance requests (replaces Clear-DB's "MNT code gen")."""

from odoo.tests import TransactionCase, tagged

from ..models.maintenance_request import MNT_SEQUENCE


@tagged("post_install", "-at_install")
class TestMaintenanceReference(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        sequences = cls.env["ir.sequence"]
        # The real sequences ship in BugFix-Studio-Misc; make sure one exists here.
        if not sequences.search(
            [
                ("code", "=", MNT_SEQUENCE),
                ("company_id", "in", [cls.env.company.id, False]),
            ]
        ):
            sequences.create(
                {
                    "name": "MNT code gen (test)",
                    "code": MNT_SEQUENCE,
                    "prefix": "MNT/%(year)s/",
                    "padding": 5,
                    "company_id": cls.env.company.id,
                }
            )

    def _request(self, subject):
        return self.env["maintenance.request"].create({"name": subject})

    def test_reference_assigned_once_subject_kept(self):
        request = self._request("Screen not working")
        self.assertTrue(request.reference.startswith("MNT/"))
        self.assertEqual(request.name, "Screen not working")
        reference = request.reference
        request.write({"name": "Screen flickers", "description": "edited"})
        self.assertEqual(request.reference, reference, "saving must not renumber")
        self.assertEqual(request.name, "Screen flickers")

    def test_next_request_gets_next_number(self):
        first = self._request("A")
        second = self._request("B")
        self.assertNotEqual(first.reference, second.reference)
        self.assertGreater(second.reference, first.reference)

    def test_copy_gets_its_own_number(self):
        request = self._request("Original")
        self.assertNotEqual(request.copy().reference, request.reference)

    def test_no_sequence_no_crash(self):
        self.env["ir.sequence"].search([("code", "=", MNT_SEQUENCE)]).unlink()
        request = self._request("No numbering configured")
        self.assertFalse(request.reference)
