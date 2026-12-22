class AppConfig:
    debug_mode = False
    log_level = "INFO"
    @classmethod
    def enable_debug_mode(cls):
        cls.debug_mode = True
        cls.log_level = "DEBUG"
        print("Debug mode enabled")
    @classmethod
    def disable_debug_mode(cls):
        cls.debug_mode = False
        cls.log_level = "INFO"
        print("Debug mode disabled")
    @classmethod
    def get_config(cls):
        return f"Debug Mode: {cls.debug_mode}, Log Level: {cls.log_level}"

# Penggunaan
print(AppConfig.get_config())  # Output: Debug Mode: False, Log Level: INFO
AppConfig.enable_debug_mode()
print(AppConfig.get_config())  # Output: Debug Mode: True, Log Level: DEBUG
AppConfig.disable_debug_mode()
print(AppConfig.get_config())  # Output: Debug Mode: False, Log Level: INFO
