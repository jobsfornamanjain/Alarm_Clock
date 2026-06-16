def main():
    manager = AlarmManager()
    schedular = AlarmSchedular(manager)
    schedular.start()
    print("Alarm Clock")
    print("Commands:")
    print("add HH:MM")
    print("list")
    print("delete ID")
    print("exit")

    try:
        while True:
            command = input("> ").strip()
            if command.startswith("add"):
                parts = command.split(maxsplit=1)
                if len(parts) < 2:
                    print("Usage: add HH:MM")
                    contine
                manager.add_alarm(parts[1])
            elif command =="list":
                manager.list_alarms()
            elif command.startswith("delete"):
                parts = command.split()
                if len(parts) !=2 :
                    print("Usage : delete ID")
                    contine
        manager.delete_alarm(int(parts[1]))
        elif command == "exit":
            break 
        else:
            print("Unknown command.")
    except KeyboardInterrupt :
        print("\nShutting down...")
    finally:
        schedular.stop()
if__name__ == "__main__":
    main() 