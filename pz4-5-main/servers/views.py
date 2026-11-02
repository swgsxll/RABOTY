from django.http import HttpResponse
from servers.singleton import AuditLogger
from servers.models import AuditEventFactory


def index(request):
    logger = AuditLogger()

    logger.log(AuditEventFactory.create("select", "alice", "users"))
    logger.log(AuditEventFactory.create("insert", "bob", "orders"))

    events = "\n".join(f"<li>{e.get_info()}</li>" for e in logger.get_all())

    html = f"""
    <h1>Аудит БД</h1>
    <p>Singleton ID: {id(logger)}</p>
    <ul>{events}</ul>
    <p><a href="/servers/select/">Только SELECT</a></p>
    """
    return HttpResponse(html)


def select_only(request):
    logger = AuditLogger()
    events = [e for e in logger.get_all() if "SELECT" in e.get_info()]
    events_html = "\n".join(f"<li>{e.get_info()}</li>" for e in events)

    html = f"""
    <h1>Только SELECT</h1>
    <ul>{events_html}</ul>
    <p><a href="/servers/">← Назад</a></p>
    """
    return HttpResponse(html)