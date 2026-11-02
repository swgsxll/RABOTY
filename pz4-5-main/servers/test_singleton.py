from servers.singleton import AuditLogger

print("ТЕСТ SINGLETON")
print("=" * 40)

logger1 = AuditLogger()
logger2 = AuditLogger()

print(f"logger1 is logger2: {logger1 is logger2}")
print(f"id(logger1): {id(logger1)}")
print(f"id(logger2): {id(logger2)}")

logger1.log("test event")
print(f"События в logger2: {logger2.get_all()}")

print("\n✓ Singleton работает!")