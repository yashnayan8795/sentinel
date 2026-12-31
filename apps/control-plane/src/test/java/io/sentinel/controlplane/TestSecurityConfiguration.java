package io.sentinel.controlplane;

import io.sentinel.controlplane.platform.CorrelationIdFilter;
import org.springframework.boot.test.context.TestConfiguration;
import org.springframework.context.annotation.Bean;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.context.SecurityContextHolderFilter;

@TestConfiguration(proxyBeanMethods = false)
public class TestSecurityConfiguration {
    @Bean
    SecurityFilterChain testSecurity(HttpSecurity http, CorrelationIdFilter correlationIdFilter) throws Exception {
        return http.csrf(csrf -> csrf.disable())
                .addFilterBefore(correlationIdFilter, SecurityContextHolderFilter.class)
                .authorizeHttpRequests(requests -> requests.anyRequest().permitAll())
                .build();
    }
}
