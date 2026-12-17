package de.hstr.ds.camel;

public class Measurement {
    private String timestamp;
    private String machineId;
    private String sensor;
    private double value;

    public String getTimestamp() {
        return timestamp;
    }

    public String getMachineId() {
        return machineId;
    }

    public String getSensor() {
        return sensor;
    }

    public double getValue() {
        return value;
    }

    public boolean isWarning() {
        return ("pressure".equals(sensor) && value > 5)
            || ("temperature".equals(sensor) && value > 50);
    }
}
