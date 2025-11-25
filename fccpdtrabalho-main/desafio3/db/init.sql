CREATE TABLE produtos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    preco NUMERIC(10,2)
);

INSERT INTO produtos (nome, preco) VALUES
('Café Gourmet', 29.90),
('Headset Pro Gamer', 399.00),
('Teclado Mecânico RGB', 599.90);
