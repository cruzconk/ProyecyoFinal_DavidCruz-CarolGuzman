EXPECTED_FEATURES = [f'f{i+1}' for i in range(8)]

def parse_features_from_form(form):
    vals = []
    for name in EXPECTED_FEATURES:
        if name not in form:
            raise ValueError(f'Missing feature {name}')
        try:
            vals.append(float(form[name]))
        except ValueError:
            raise ValueError(f'Invalid numeric value for {name}')
    if len(vals) != 8:
        raise ValueError('Expected 8 features')
    return vals

def parse_features_from_json(json_data):
    if isinstance(json_data, list):
        if len(json_data) != 8:
            raise ValueError('Expected 8 features in list')
        try:
            return [float(x) for x in json_data]
        except Exception:
            raise ValueError('Could not convert JSON features to floats')
    elif isinstance(json_data, dict):
        return parse_features_from_form(json_data)
    else:
        raise ValueError('Unexpected JSON format for features')

