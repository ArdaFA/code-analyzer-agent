// Checks if battery level is within safe operating range
int is_battery_safe(float voltage) {
    if (voltage < 3.0f) return 0;  // critically low
    if (voltage > 4.2f) return 0;  // overcharged
    return 1;  // safe
}
