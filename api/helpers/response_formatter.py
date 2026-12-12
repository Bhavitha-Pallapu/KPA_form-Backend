"""
Response formatter helper for Railway Maintenance Forms (API app copy)
"""


def _format_date(value):
    """Return dates in JSON-compatible ISO 8601 format."""
    if hasattr(value, 'isoformat'):
        return value.isoformat()
    return value


def _success_response(data, message):
    return {
        'data': data,
        'message': message,
        'success': True,
    }


def format_bogie_checksheet_response(bogie_checksheet):
    """Format the response for a submitted bogie checksheet."""
    data = {
        'formNumber': bogie_checksheet.form_number,
        'inspectionBy': bogie_checksheet.inspection_by,
        'inspectionDate': _format_date(bogie_checksheet.inspection_date),
        'status': 'Saved',
    }
    return _success_response(
        data,
        'Bogie checksheet submitted successfully.',
    )


def format_wheel_specification_post_response(wheel_spec):
    """Format the response for a submitted wheel specification."""
    data = {
        'formNumber': wheel_spec.form_number,
        'status': 'Saved',
        'submittedBy': wheel_spec.submitted_by,
        'submittedDate': _format_date(wheel_spec.submitted_date),
    }
    return _success_response(
        data,
        'Wheel specification submitted successfully.',
    )


WHEEL_SPECIFICATION_FIELDS = {
    'axleBoxHousingBoreDia': 'axle_box_housing_bore_dia',
    'bearingSeatDiameter': 'bearing_seat_diameter',
    'condemningDia': 'condemning_dia',
    'intermediateWWP': 'intermediate_wwp',
    'lastShopIssueSize': 'last_shop_issue_size',
    'rollerBearingBoreDia': 'roller_bearing_bore_dia',
    'rollerBearingOuterDia': 'roller_bearing_outer_dia',
    'rollerBearingWidth': 'roller_bearing_width',
    'treadDiameterNew': 'tread_diameter_new',
    'variationSameAxle': 'variation_same_axle',
    'variationSameBogie': 'variation_same_bogie',
    'variationSameCoach': 'variation_same_coach',
    'wheelDiscWidth': 'wheel_disc_width',
    'wheelGauge': 'wheel_gauge',
    'wheelProfile': 'wheel_profile',
}


def format_wheel_specification_get_response(wheel_specs):
    """Format the response for fetched wheel specifications."""
    formatted_specs = [
        {
            'fields': {
                api_name: getattr(spec, model_name)
                for api_name, model_name in WHEEL_SPECIFICATION_FIELDS.items()
            },
            'formNumber': spec.form_number,
            'submittedBy': spec.submitted_by,
            'submittedDate': _format_date(spec.submitted_date),
        }
        for spec in wheel_specs
    ]

    return _success_response(
        formatted_specs,
        'Filtered wheel specification forms fetched successfully.',
    )
