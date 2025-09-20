CREATE TABLE users (
        username VARCHAR NOT NULL, 
        hashed_password VARCHAR, 
        full_name VARCHAR, 
        email VARCHAR, 
        disabled BOOLEAN, 
        PRIMARY KEY (username)
);

INSERT INTO users (username, hashed_password, full_name, email, disabled)
VALUES ('admin', '123456', 'admin', 'admin@example.com', FALSE);