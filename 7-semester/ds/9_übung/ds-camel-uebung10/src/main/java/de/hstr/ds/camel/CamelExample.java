package de.hstr.ds.camel;

import java.util.concurrent.CountDownLatch;

import org.apache.camel.CamelContext;
import org.apache.camel.builder.RouteBuilder;
import org.apache.camel.impl.DefaultCamelContext;
import org.apache.camel.model.dataformat.JsonLibrary;

public class CamelExample {
    public static void main(String[] args) throws Exception {
        CountDownLatch stopSignal = new CountDownLatch(1);
        try (CamelContext context = new DefaultCamelContext()) {
            context.addRoutes(new RouteBuilder() {
                @Override
                public void configure() throws Exception {
                    from("stream:file?fileName=src/main/resources/measurements.json")
                        .choice()
                            .when(body().isEqualTo("STOP"))
                                .bean(stopSignal, "countDown")
                            // Bis Camel beendet ist, können noch Zeilen eintreffen.
                            .when(exchange -> stopSignal.getCount() > 0)
                                .unmarshal().json(JsonLibrary.Jackson, Measurement.class)
                                .filter().ognl("request.body.warning")
                                .marshal().json(JsonLibrary.Jackson)
                                .convertBodyTo(String.class)
                                .to("stream:err");
                }
            });
            context.start();
            stopSignal.await();
            context.shutdown();
        }
    }
}
