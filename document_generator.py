from docxtpl import DocxTemplate


def generate_certificate(
    template_path,
    certificate_path,
    context
):

    # Load template
    doc = DocxTemplate(template_path)

    doc.render(context)

    doc.save(certificate_path)