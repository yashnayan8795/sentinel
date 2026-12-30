package org.sentinel.qualification;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Savepoint;
import java.sql.SQLException;
import org.junit.jupiter.api.Assumptions;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

class PostgresPersistenceTest {
    @Test
    void restrictedRuntimeCanPersistReadAndRejectInvalidSyntheticData() throws Exception {
        String url = System.getenv("SENTINEL_DB_URL");
        String user = System.getenv("SENTINEL_DB_USER");
        String password = System.getenv("SENTINEL_DB_PASSWORD");
        Assumptions.assumeTrue(url != null && user != null && password != null,
                "PostgreSQL integration proof requires explicit local environment variables");

        String id = "m03-persistence-proof";
        try (Connection connection = DriverManager.getConnection(url, user, password)) {
            connection.setAutoCommit(false);
            try (PreparedStatement insert = connection.prepareStatement(
                    "INSERT INTO qualification.synthetic_record(record_id, summary) VALUES (?, ?) ON CONFLICT (record_id) DO NOTHING")) {
                insert.setString(1, id);
                insert.setString(2, "synthetic persistence proof");
                int inserted = insert.executeUpdate();
                assertTrue(inserted == 0 || inserted == 1);
            }
            Savepoint beforeInvalid = connection.setSavepoint();
            assertThrows(SQLException.class, () -> {
                try (PreparedStatement insert = connection.prepareStatement(
                        "INSERT INTO qualification.synthetic_record(record_id, summary) VALUES (?, ?)")) {
                    insert.setString(1, id + "-invalid");
                    insert.setString(2, "   ");
                    insert.executeUpdate();
                }
            });
            connection.rollback(beforeInvalid);
            try (PreparedStatement query = connection.prepareStatement(
                    "SELECT summary FROM qualification.synthetic_record WHERE record_id = ?")) {
                query.setString(1, id);
                try (ResultSet rows = query.executeQuery()) {
                    if (!rows.next()) throw new AssertionError("inserted synthetic row was not readable");
                    assertEquals("synthetic persistence proof", rows.getString(1));
                }
            }
            try (PreparedStatement vector = connection.prepareStatement(
                    "SELECT '[0,0,0]'::vector <-> '[1,1,1]'::vector")) {
                try (ResultSet rows = vector.executeQuery()) {
                    if (!rows.next()) throw new AssertionError("pgvector distance query returned no row");
                    assertEquals(Math.sqrt(3.0), rows.getDouble(1), 0.00001);
                }
            }
            connection.commit();
        }
    }
}
