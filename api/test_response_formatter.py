from datetime import date
from types import SimpleNamespace

from django.test import SimpleTestCase

from api.helpers.response_formatter import (
    format_bogie_checksheet_response,
    format_wheel_specification_get_response,
    format_wheel_specification_post_response,
)


class ResponseFormatterTests(SimpleTestCase):
    def test_bogie_response_uses_model_metadata(self):
        bogie = SimpleNamespace(
            form_number='BOGIE-001',
            inspection_by='inspector-1',
            inspection_date=date(2026, 12, 12),
        )

        response = format_bogie_checksheet_response(bogie)

        self.assertTrue(response['success'])
        self.assertEqual(response['data']['formNumber'], 'BOGIE-001')
        self.assertEqual(response['data']['inspectionBy'], 'inspector-1')
        self.assertEqual(response['data']['inspectionDate'], '2026-12-12')

    def test_wheel_post_response_uses_model_metadata(self):
        wheel = SimpleNamespace(
            form_number='WHEEL-001',
            submitted_by='user-1',
            submitted_date=date(2026, 12, 12),
        )

        response = format_wheel_specification_post_response(wheel)

        self.assertTrue(response['success'])
        self.assertEqual(response['data']['formNumber'], 'WHEEL-001')
        self.assertEqual(response['data']['submittedBy'], 'user-1')
        self.assertEqual(response['data']['submittedDate'], '2026-12-12')

    def test_wheel_get_response_formats_each_record(self):
        wheel = SimpleNamespace(
            axle_box_housing_bore_dia='280',
            bearing_seat_diameter='130',
            condemning_dia='840',
            intermediate_wwp='100',
            last_shop_issue_size='920',
            roller_bearing_bore_dia='130',
            roller_bearing_outer_dia='280',
            roller_bearing_width='93',
            tread_diameter_new='915',
            variation_same_axle='0.5',
            variation_same_bogie='0.8',
            variation_same_coach='1',
            wheel_disc_width='135',
            wheel_gauge='1600',
            wheel_profile='S1002',
            form_number='WHEEL-002',
            submitted_by='user-2',
            submitted_date=date(2026, 12, 12),
        )

        response = format_wheel_specification_get_response([wheel])

        self.assertTrue(response['success'])
        self.assertEqual(len(response['data']), 1)
        self.assertEqual(response['data'][0]['formNumber'], 'WHEEL-002')
        self.assertEqual(response['data'][0]['fields']['treadDiameterNew'], '915')
        self.assertEqual(response['data'][0]['submittedDate'], '2026-12-12')
