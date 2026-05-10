def load_template(filepath):
    """Load email template from file"""
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except FileNotFoundError:
        raise Exception(f"Template file not found: {filepath}")


def personalize_template(template, name, message):
    """Personalize template with name and message"""
    return template.format(name=name, message=message)
