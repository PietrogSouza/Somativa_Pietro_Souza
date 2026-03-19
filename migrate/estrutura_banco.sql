CREATE DATABASE db_somativa;

USE db_somativa;

CREATE TABLE tb_aluno (
	cod_aluno int primary key auto_increment,
	nome VARCHAR(60),
	situacao VARCHAR(20),
	foto VARCHAR(80)
);

CREATE TABLE tb_comentario (
	cod_comentario int primary key auto_increment,
    nome VARCHAR(60),
    comentario TEXT
);