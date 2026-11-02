from servers.models import AuditEventFactory

print("ТЕСТ FACTORY")
print("=" * 40)

print("\n1. Создаём события:")
ev1 = AuditEventFactory.create("select", "alice", "users")
print(f"✓ {ev1.get_info()}")

ev2 = AuditEventFactory.create("insert", "bob", "orders")
print(f"✓ {ev2.get_info()}")

print("\n2. Обработка ошибок:")
try:
    AuditEventFactory.create("drop", "hacker", "users")
except ValueError as e:
    print(f"✓ Ошибка: {e}")

print("\n✓ Factory работает!")