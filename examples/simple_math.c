// Calculates average altitude from sensor readings
float calculate_average_altitude(float readings[], int count) {
    if (count <= 0) return -1.0f;
    float sum = 0.0f;
    for (int i = 0; i < count; i++) {
        sum += readings[i];
    }
    return sum / count;
}
