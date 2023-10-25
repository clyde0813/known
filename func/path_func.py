from hosting.models import UnavailablePath, HTML


def path_adjust(path):
    path = str(path).replace(" ", "").replace("/", "").replace(".", "")
    return path


def path_check(path):
    if len(path) == 0:
        return False
    if len(path) >= 1000:
        return False
    if UnavailablePath.objects.filter(path=path).exists():
        return False
    if HTML.objects.filter(path=path).exists():
        return False
    return True
