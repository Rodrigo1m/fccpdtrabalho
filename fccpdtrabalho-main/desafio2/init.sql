-- Criação de tabela de produtos
CREATE TABLE produtos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    categoria VARCHAR(50),
    preco NUMERIC(10,2)
);

-- Dados iniciais
INSERT INTO produtos (nome, categoria, preco) VALUES
('Notebook Pro X', 'Tecnologia', 5999.90),
('Cadeira Ergonômica Z', 'Escritório', 899.50),
('Monitor UltraWide 34"', 'Tecnologia', 2499.00);
