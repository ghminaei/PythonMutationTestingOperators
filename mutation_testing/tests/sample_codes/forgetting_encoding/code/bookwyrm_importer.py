from io import TextIOWrapper


class BaseImporter:
    def __init__(self):
        self.encoding = "utf-8"


class Lib1Importer(BaseImporter):
    def __init__(self):
        super().__init__()
        self.encoding = "utf-8"


class Lib2Importer(BaseImporter):
    def __init__(self):
        super().__init__()
        self.encoding = "ISO-8859-1"


class Lib3Importer(BaseImporter):
    def __init__(self):
        super().__init__()
        self.encoding = "ASCII"


def post(request):
    source = request.get("source")
    if source == "Lib1":
        importer = Lib1Importer()
    elif source == "Lib2":
        importer = Lib2Importer()
    else:
        importer = Lib3Importer()

    return TextIOWrapper(request.get("csv_file"), encoding=importer.encoding)
