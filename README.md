# Analisador de Logs

Script em Python que lê logs de autenticação do SSH e identifica endereços IP com muitas falhas de login, um sinal comum de ataque de força bruta.

## Problema ou objetivo

Em servidores, tentativas de ataque aparecem nos logs como muitas falhas de login vindas do mesmo IP. Ler isso manualmente é inviável. O objetivo é automatizar a análise e apontar os IPs suspeitos, praticando Python aplicado à segurança defensiva.

## Minha contribuição

Projeto individual. Montei o repositório, executei e testei o script com o log de exemplo e documentei o projeto.

## Ferramentas e métodos

- Linguagem: Python 3
- Módulos: `re` (expressões regulares), `collections.Counter`, `sys`
- Método: leitura do log linha por linha, extração do usuário e do IP de cada falha com expressão regular e contagem de falhas por IP
- Dados de teste: log **fictício** (`logs/auth_exemplo.log`) com 3 ataques simulados e usuários legítimos

## Como executar

1. Instale o [Python 3](https://www.python.org/downloads/).
2. Clone o repositório:
   ```bash
   git clone https://github.com/EdjairFilho/analisador-de-logs.git
   cd analisador-de-logs
   ```
3. Execute:
   ```bash
   python analisador.py logs/auth_exemplo.log
   ```

> Uso exclusivamente educacional. O log de exemplo é fictício e não contém dados reais.

## Evidências

Resultado da execução com o log de exemplo: 85 falhas no total, com os 3 ataques simulados no topo da lista (203.0.113.45, 198.51.100.23 e 203.0.113.99).

<img width="1735" height="256" alt="Captura de tela 2026-11-27 041512" src="https://github.com/user-attachments/assets/7dba78b0-3f71-48ab-a0ed-cc7cd2626969" />

## Aprendizados e limitações

- **Aprendi:** a extrair informações de logs com expressões regulares e a contar eventos por origem.
- **Limitações (versão 1):** o script só conta o total de falhas por IP. Ainda não considera o intervalo de tempo, então um IP com poucas falhas espalhadas por horas pode parecer tão suspeito quanto um ataque rápido.

## Próximos passos

- Detectar força bruta por janela de tempo (muitas falhas em poucos minutos)
- Gerar relatório em arquivo (texto ou CSV)
- Receber o limite de falhas por linha de comando

## Referências e créditos

- [Documentação do módulo `re`](https://docs.python.org/3/library/re.html)
- [OWASP: Blocking Brute Force Attacks](https://owasp.org/www-community/controls/Blocking_Brute_Force_Attacks)
- Código inicial elaborado com apoio de IA (Claude), revisado e testado por mim.
