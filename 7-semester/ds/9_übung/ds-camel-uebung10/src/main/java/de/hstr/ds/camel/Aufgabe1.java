package de.hstr.ds.camel;

import org.apache.camel.CamelContext;
import org.apache.camel.builder.RouteBuilder;
import org.apache.camel.impl.DefaultCamelContext;

public class Aufgabe1 {
    public static void main(String[] args) throws Exception {
        try (CamelContext context = new DefaultCamelContext()) {
            context.addRoutes(new RouteBuilder() {
                @Override
                public void configure() throws Exception {
                    from("stream:file?fileName=src/main/resources/measurements.json")
                        .choice()
                            .when(body().contains("pressure"))
                                .to("stream:file?fileName=./pressure.log")
                            .when(body().contains("temperature"))
                                .to("stream:file?fileName=./temperature.log")
                        .end();
                }
            });
            context.start();
            while (true) {
                Thread.sleep(1000);
            }
        }
    }
}
