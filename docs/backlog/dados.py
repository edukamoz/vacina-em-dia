"""Fonte do backlog do Vacina em Dia (gera itens.json e docs/24-backlog.md).

Rode `python docs/backlog/dados.py` depois de editar. O `itens.json` alimenta a importação para o
GitHub Projects (`scripts/backlog-github.mjs`). Os estados seguem a convenção do professor:
A fazer, Em andamento, Em análise e Concluído. "Concluído" só entra pela lista CONCLUIDOS abaixo, por
decisão do autor e só para o que tem prova (PR mesclado, CI verde e, quando cabe, teste do autor em aparelho).
"""
import json
import os

EPICOS = [
    ('E1', 'Fundação e documentação', 'SCRUM-5'),
    ('E2', 'Infraestrutura, Azure e DevOps', 'SCRUM-6'),
    ('E3', 'Conta e privacidade', 'SCRUM-7'),
    ('E4', 'Família e calendário vacinal', 'SCRUM-8'),
    ('E5', 'Doses e lembretes', 'SCRUM-9'),
    ('E6', 'PLN: voz e chatbot', 'SCRUM-10'),
    ('E7', 'Qualidade e testes', 'SCRUM-11'),
    ('E8', 'Versão completa', 'SCRUM-12'),
    ('E9', 'Experiência e design', None),
]

SPRINTS = {
    1: ('Sprint 1', '06/10 a 12/10'), 2: ('Sprint 2', '13/10 a 19/10'), 3: ('Sprint 3', '20/10 a 26/10'),
    4: ('Sprint 4', '27/10 a 02/11'), 5: ('Sprint 5', '03/11 a 09/11'), 6: ('Sprint 6', '10/11 a 19/11'),
}

AF, EA, AN, CO = 'A fazer', 'Em andamento', 'Em análise', 'Concluído'

# Itens dados como Concluídos pelo autor em 23/10/2026. Critério: PR mesclado com o CI verde, sem nota
# de verificação pendente e, onde havia pendência de aparelho (Pix, caderneta por foto, assistente), o
# teste do autor em celular. Para reabrir um item, tire o código da lista.
CONCLUIDOS = {'B01', 'B04', 'B06', 'B07', 'B08', 'B12', 'B16', 'B17', 'B18', 'B19', 'B21', 'B24', 'B26', 'B27', 'B28', 'B29', 'B30', 'B38', 'B42', 'B43', 'B49', 'B50', 'B52', 'B53', 'B55', 'B56', 'B57', 'B58', 'B59', 'B60', 'B61', 'B64'}
M, S, C, W = 'Must', 'Should', 'Could', "Won't (por enquanto)"


def item(id_, jira, titulo, epico, prio, pessoas, reqs, criterios, estado, sprint, evidencia='', nota=''):
    if id_ in CONCLUIDOS:
        estado = CO
    return {
        'id': id_, 'jira': jira, 'titulo': titulo, 'epico': epico, 'prioridade': prio, 'personas': pessoas,
        'requisitos': reqs, 'criterios': criterios, 'estado': estado, 'sprint': sprint,
        'evidencia': evidencia, 'nota': nota,
    }


CURTOS = {'B81': 'Apresentação animada pela rolagem', 'B01': 'Cadastro e login (RF01)', 'B02': 'Recuperar a senha por e-mail', 'B03': 'Consentimento, privacidade e exclusão de dados (RF09)', 'B04': 'Gerenciar a família (RF02)', 'B05': 'Calendário vacinal por idade (RF03)', 'B06': 'Histórico de doses (RF08)', 'B07': 'Registrar e acompanhar doses (RF04)', 'B08': 'Dose avulsa', 'B09': 'Lembretes e doses atrasadas (RF05)', 'B10': 'Busca por voz (RF06)', 'B11': 'Chatbot de dúvidas (RF07)', 'B12': 'Assistente em janela de chat', 'B13': 'Mapa de postos de saúde (RF10)', 'B14': 'Exportar carteira em PDF (RF11)', 'B15': 'Compartilhar com cuidador (RF12)', 'B16': 'Provisionar recursos na Azure', 'B17': 'Monorepo, ESLint, Prettier e TypeDoc', 'B18': 'Pipeline de CI', 'B19': 'Containerizar com Docker', 'B20': 'Custo na Azure e alertas de orçamento', 'B21': 'Migrações e persistência no Azure SQL', 'B22': 'Aquecer o banco para o primeiro login', 'B23': 'Repositório público e proteção do GitHub', 'B24': 'Plano de teste', 'B25': 'Teste de caixa preta', 'B26': 'UML de estados e casos de teste', 'B27': 'Testes automatizados com Jest', 'B28': 'Segurança (OWASP) e carga leve', 'B29': 'Modelagem UML e DER', 'B30': 'Decisões técnicas em ADRs', 'B31': 'Documentação de Desenvolvimento', 'B32': 'Documentação Técnica', 'B33': 'Documentação do Usuário', 'B34': 'Panfleto A4', 'B35': 'Roteiro e apresentação final', 'B36': 'Empacotar a entrega (PDFs e zip)', 'B38': 'Registrar as decisões sobre licença dos dados, Jest e datas', 'B39': 'Revisar dataset do chatbot e termo de consentimento', 'B40': 'Testar em celulares reais e com leitor de tela', 'B41': 'Design system para mobile e web', 'B42': 'Redesenho visual web e celular', 'B43': 'Tamanho do texto e reduzir movimento', 'B44': 'Atualizar o Figma para a versão 2', 'B45': 'Tela para tablet', 'B46': 'Animações extras (inclinação 3D, painel e folha)', 'B47': 'Ícones do app e da aba', 'B48': 'Confirmar e-mail no cadastro', 'B49': 'Testes de ponta a ponta e de acessibilidade', 'B50': 'Painel de métricas do chatbot', 'B51': 'App instalável (PWA)', 'B52': 'Telas em janela (modal)', 'B53': 'Apoiar o projeto com Pix', 'B54': 'Foto de perfil (armazenamento de arquivos)', 'B55': 'Foto do documento com extração de dados', 'B56': 'Primeira tela por ambiente e app instalado no Android', 'B57': 'APK do Android nas Releases do GitHub', 'B58': 'Técnicas das aulas de PLN: comparação e busca com embeddings', 'B59': 'Novidades de saúde do Ministério da Saúde', 'B60': 'Painel de gráficos', 'B61': 'Assistente com poder sobre a conta', 'B62': 'Domínio próprio e gratuito para o site', 'B63': 'Estratégias de teste das aulas: caixa branca, exploratório, regressão e ambientes', 'B64': 'Postman e testes por pares e aleatórios', 'B65': 'Gestão de testes no GitHub Projects (equivalente ao Xray)', 'B66': 'Backlog com responsável, datas, peso e tempo; limpeza do repositório', 'B67': 'Automação de testes web com Robot Framework', 'B68': 'Testes no Jira com Xray (atividade da aula)', 'B69': 'Recorrência de vacinas', 'B70': 'Notificações no aparelho', 'B71': 'Notificações pelo servidor e pelo navegador', 'B72': 'Vigia do calendário oficial', 'B73': 'Vacinas de animais de estimação', 'B74': 'Vacinas para viagem', 'B75': 'Informações sobre cada vacina', 'B76': 'Contingência no Google Cloud', 'B77': 'Redesenho visual v3 (web e celular)', 'B78': 'Foto por pessoa da família', 'B79': 'Produção no Google Cloud (saída da Azure)', 'B80': 'Voz pelo Google Speech-to-Text'}

ITENS = [
    # ---------------- E3 Conta e privacidade
    item('B01', 'SCRUM-13', 'Como responsável por uma família, quero criar uma conta e entrar com e-mail e senha, para ter minha carteira em qualquer aparelho (RF01)',
         'E3', M, 'PE1, PE2, PE3', 'RF01; RNF02, RNF03, RNF09',
         ['Cadastro e login com e-mail e senha; senha guardada só como hash.', 'A sessão expira em 15 minutos e se renova sem pedir a senha de novo.', 'Excesso de tentativas de login é bloqueado por um tempo.', 'Mensagens de erro em linguagem simples, sem revelar se o e-mail existe.'],
         AN, 2, 'ADR-014; CT-AUTH-*; docs/14-login-proprio.md'),
    item('B02', None, 'Como usuária que esqueceu a senha, quero recebê-la por e-mail para redefinir, para voltar a usar o app sem perder meus dados',
         'E3', S, 'PE1, PE3', 'RF01; RNF02',
         ['O pedido de recuperação responde igual exista ou não o e-mail.', 'O e-mail traz um link de uso único e de validade curta.', 'Depois de redefinir, as sessões antigas deixam de valer.'],
         AN, 2, 'ADR-015; CT-AUTH-*; reset-screens.test.tsx'),
    item('B03', 'SCRUM-14', 'Como responsável, quero aceitar um termo de consentimento claro e poder excluir minha conta e todos os dados, para ter controle sobre meus dados de saúde (RF09)',
         'E3', M, 'PE1, PE2, PE3', 'RF09; RNF02, RNF03',
         ['O primeiro acesso exige aceitar o termo; o aceite fica registrado com a versão.', 'Termos de uso e Política de privacidade acessíveis antes e depois do login.', 'Excluir a conta apaga a conta, os membros e as doses, com confirmação.', 'Nenhum CPF nem Cartão Nacional de Saúde é coletado.'],
         AN, 4, 'docs/18-termos-e-privacidade.md; CT-APP-C*, CT-APP-X*',
         'O texto dos termos é rascunho a validar (ver B39).'),
    # ---------------- E4 Família e calendário
    item('B04', 'SCRUM-15', 'Como cuidadora, quero cadastrar as pessoas da minha família (com parentesco), para acompanhar a vacinação de todas em uma só conta (RF02)',
         'E4', M, 'PE1, PE3', 'RF02; RNF03, RNF04',
         ['Incluir, editar e excluir pessoas com nome, data de nascimento e, opcionalmente, gestante e parentesco.', 'Cada pessoa mostra o resumo de doses (aplicadas, pendentes e atrasadas).', 'Só o dono da conta enxerga e altera seus membros.'],
         AN, 3, 'CT-FAM-*; telas Família e Nova pessoa'),
    item('B05', 'SCRUM-16', 'Como mãe, quero ver o calendário vacinal de cada pessoa conforme a idade, com fonte e versão, para saber o que é indicado e quando (RF03)',
         'E4', M, 'PE1, PE2, PE3', 'RF03; RNF04, RNF10',
         ['As doses são geradas pela data de nascimento e pelo calendário oficial do PNI.', 'Toda tela com conteúdo vacinal mostra fonte e versão do calendário.', 'O aviso de que o app não substitui a caderneta oficial está sempre visível.'],
         AN, 3, 'docs/10-calendario-vacinal.md; CT-CAL-*, CT-G*',
         'Confirmar com o autor a fonte e a data do calendário em uso (CLAUDE.md §8).'),
    item('B06', 'SCRUM-17', 'Como cuidadora, quero consultar o histórico de doses de cada pessoa, para ter a caderneta digital à mão (RF08)',
         'E4', M, 'PE1, PE3', 'RF08; RNF01, RNF04',
         ['O histórico lista aplicadas e canceladas com data, em até 3 toques da tela inicial.', 'Doses avulsas aparecem com a etiqueta "Adicionada por você".'],
         AN, 4, 'CT-APP-H*'),
    # ---------------- E5 Doses e lembretes
    item('B07', 'SCRUM-18', 'Como responsável, quero agendar, registrar como aplicada, reagendar ou cancelar uma dose, para manter o registro certo (RF04)',
         'E5', M, 'PE1, PE3', 'RF04; RNF01, RNF07, RNF10',
         ['Só as transições válidas do ciclo de vida são aceitas; as demais respondem com erro 409 e o estado não muda.', 'Atrasar só acontece pela rotina de prazo, nunca pelo app.', 'Cancelar pede confirmação; datas respeitam as regras (agendar e reagendar de hoje em diante; aplicar até hoje).'],
         AN, 3, 'docs/03-uml/estados-dose.md; CT-T*, CT-E*, 42 casos de estados'),
    item('B08', None, 'Como cuidadora, quero cadastrar uma dose que não está no calendário (dose avulsa), para registrar tudo que a pessoa tomou',
         'E5', S, 'PE1, PE3', 'RF04; RNF10',
         ['A dose avulsa tem nome e dose em texto livre e segue o mesmo ciclo de estados.', 'Aparece com a etiqueta "Adicionada por você", distinta das doses oficiais.'],
         AN, 3, 'ADR-016; caixa preta de dose avulsa'),
    item('B09', 'SCRUM-19', 'Como mãe, quero receber lembretes antes da data de cada dose e ver as atrasadas em destaque, para não esquecer (RF05)',
         'E5', M, 'PE1, PE2, PE3', 'RF05; RNF01, RNF05',
         ['Dose pendente com data gera lembrete com antecedência de 7 dias e de 1 dia (configurável).', 'Dose atrasada aparece em "Precisam de atenção" com texto, ícone e cor.', 'O e-mail de lembrete traz só quantidades, nunca nomes nem datas de nascimento.'],
         AN, 4, 'CT-LEM-*; docs/02-requisitos.md'),
    # ---------------- E6 PLN
    item('B10', 'SCRUM-20', 'Como idoso, quero perguntar por voz sobre vacinas e o calendário, para consultar sem digitar (RF06)',
         'E6', M, 'PE2, PE1', 'RF06; RNF01, RNF04, RNF09',
         ['A resposta chega em até 3 s em 90% das requisições.', 'Se o reconhecimento falhar, a pessoa vê uma mensagem clara e pode digitar.', 'O áudio não é guardado.', 'Funciona no celular e na web (com limitações documentadas).'],
         AN, 4, 'docs/11-assistente-pln.md; CT-AST-*, CT-WAV-*',
         'Falta testar com microfone real e com o público (ver B40).'),
    item('B11', 'SCRUM-21', 'Como mãe, quero tirar dúvidas frequentes no chat, com respostas curadas e fonte, para me informar sem orientação médica individual (RF07)',
         'E6', M, 'PE1, PE2, PE3', 'RF07; RNF01, RNF04, RNF10',
         ['A intenção é classificada por TF-IDF e SVM; F1 meta de 0,85 ou mais em conjunto de teste separado.', 'Confiança baixa devolve a resposta padrão que orienta procurar um profissional ou uma unidade de saúde.', 'Toda resposta cita a fonte oficial; nenhuma orientação médica individual.'],
         AN, 5, 'apps/nlp; docs/11-assistente-pln.md; pytest',
         'Dataset ainda precisa de revisão manual (ver B39).'),
    item('B12', None, 'Como usuária, quero abrir o assistente em uma janela de conversa sobre a tela em que estou, para perguntar sem perder o lugar',
         'E6', S, 'PE1, PE2, PE3', 'RF06, RF07; RNF04',
         ['O balão do canto abre a janela (folha no celular, janela de 400 px no computador).', 'Fechar a janela cancela uma gravação em andamento.', 'O assistente não aparece como item do menu lateral.'],
         AN, 5, 'PRs #70 e #78; janela-do-assistente.test.tsx'),
    # ---------------- E8 Versão completa
    item('B13', 'SCRUM-38', 'Como mãe, quero ver no mapa os postos de saúde perto de mim, para saber onde procurar a vacina (RF10)',
         'E8', C, 'PE1, PE3', 'RF10; RNF01, RNF03, RNF04',
         ['Lista e mapa de unidades básicas de saúde por distância, na web e no celular, sem chave de API.', 'A localização só é pedida ao tocar em "Usar minha localização" e a posição não é guardada.', 'Sem internet, a última lista fica visível e o mapa avisa; com internet, os dados oficiais são atualizados.', 'A tela avisa que nem toda unidade tem sala de vacina ("Ligue antes de ir").'],
         AN, 6, 'ADR-018; PRs #72, #73, #78',
         'Testar em celular físico e iOS (ver B40); confirmar a licença dos dados (ver B38).'),
    item('B14', 'SCRUM-39', 'Como mãe, quero exportar a carteira de vacinação em PDF, para levar à escola ou à consulta (RF11)',
         'E8', C, 'PE1, PE3', 'RF11; RNF03, RNF10',
         ['O PDF traz a pessoa, o resumo e as doses com situação e data, a fonte e a versão do calendário e o aviso de que não substitui a caderneta, em toda página.', 'Não inclui dados além dos já cadastrados.', 'Só o dono da conta alcança o PDF de seus membros.'],
         AN, 1, 'ADR-019; PR #146; docs/07-testes (CT-PDF-*)', 'Falta testar a folha de compartilhar em celular físico (ver B40).'),
    item('B15', 'SCRUM-40', 'Como cuidadora, quero que mais de uma pessoa cuide da mesma família, com convite, papéis e saída a qualquer momento, para dividirmos o cuidado (RF12)',
         'E8', S, 'PE3', 'RF12; RNF02, RNF03',
         ['Uma família tem mais de um responsável; o convite é de uso único, tem validade e é guardado só como hash.', 'O compartilhamento exige autorização explícita e pode ser revogado; cada pessoa pode sair da família.', 'Nenhuma conta enxerga dados de uma família da qual não faz parte (teste de isolamento).', 'Fica registrado quem aplicou cada dose.', 'A exclusão da conta tem regra definida para o dono (transferir ou apagar) e remove os compartilhamentos.'],
         EA, 6, 'PR #232 (API e banco); docs/05-adrs/ADR-029; CT-FAMR-*', 'Pedido de 10/11/2026: ampliado de "compartilhar com cuidador" para várias contas por família. Toca toda regra de propriedade do dado (OWASP A01); decisões em aberto: o que ocorre quando o único dono exclui a conta e se haverá visibilidade por pessoa.'),
    item('B16', 'SCRUM-22', 'Como equipe, quero a API, o banco, o cofre de segredos e o monitoramento na Azure, para o app rodar na nuvem',
         'E2', M, 'todas', 'RNF02, RNF05, RNF09',
         ['API em Azure Functions, banco Azure SQL, segredos no Key Vault e Application Insights ligados.', 'Infraestrutura descrita como código (Bicep).', 'Banco acessado por identidade gerenciada, sem senha de SQL.'],
         AN, 2, 'infra/; docs/08-infraestrutura-azure.md'),
    item('B17', 'SCRUM-23', 'Como desenvolvedora, quero o monorepo com TypeScript estrito, ESLint, Prettier e TypeDoc, para manter a qualidade do código',
         'E2', M, 'todas', 'RNF06', ['Scripts padrão (lint, typecheck, test, docs) funcionam em todos os pacotes.', 'Hooks do Git e commitlint ativos.'],
         AN, 2, 'CLAUDE.md §6'),
    item('B18', 'SCRUM-24', 'Como desenvolvedora, quero um pipeline de CI que rode lint, tipos, build, testes com cobertura, TypeDoc e auditoria, para barrar regressões',
         'E2', M, 'todas', 'RNF06, RNF07',
         ['O pipeline falha se algum teste falhar ou a cobertura ficar abaixo de 80%.', 'Roda em todo push e o job de Docker só na main.'],
         AN, 2, '.github/workflows/ci.yml'),
    item('B19', 'SCRUM-25', 'Como equipe, quero o projeto em contêineres Docker, para rodar em qualquer máquina com um comando',
         'E2', M, 'todas', 'RNF08', ['`docker compose up --build` sobe a API, o app web, o PLN e o Azurite.', 'Há guia de manutenção do Docker.'],
         AN, 5, 'docker-compose.yml; docs/17-docker-manutencao.md'),
    item('B20', 'SCRUM-26', 'Como autora, quero estimar o custo mensal na Azure e ter alertas de orçamento, para não gastar além do crédito',
         'E2', S, 'todas', 'RNF05', ['Estimativa mensal por serviço registrada.', 'Alerta de orçamento configurado na assinatura.'],
         EA, 5, 'docs/16-custos-azure.md; docs/29-migracao-azure-para-google-cloud.md', 'A estimativa da Azure existe e virou histórico (créditos acabaram em 17/11/2026). No Google Cloud há dois orçamentos de alerta (R$ 5 e R$ 50); falta a estimativa na calculadora do Google.'),
    item('B21', None, 'Como autora, quero manter o banco com migrações versionadas e a persistência no Azure SQL, para os dados sobreviverem a reinícios',
         'E2', M, 'todas', 'RNF02, RNF03', ['Migrações aplicadas por script antes do deploy.', 'Contrato do repositório testado em memória e no SQL real.'],
         AN, 3, 'ADR-004; docs/15-persistencia-sql.md; scripts/db-migrate.mjs'),
    item('B22', None, 'Como usuária, quero que o primeiro login depois de um tempo sem uso não demore, para não achar que o app travou',
         'E2', S, 'PE1, PE2, PE3', 'RNF01', ['O app acorda o banco ao abrir (GET /api/warmup), no máximo uma consulta por minuto por instância.', 'Sem manter o banco sempre ligado, para não esgotar a franquia gratuita.'],
         AN, 6, 'PR #78; docs/16-custos-azure.md', 'A espera pode continuar se a pessoa entrar antes de o banco acordar (até ~1 min).'),
    item('B23', None, 'Como autora, quero o repositório público com proteção ativada, para usar o GitHub Actions sem limite de minutos e sem expor segredos',
         'E2', S, 'todas', 'RNF02', ['Varredura do histórico sem segredos; secret scanning e push protection ligados.', 'Branch main protegida e workflows só com permissão de leitura.'],
         AN, 6, 'docs/00-handoff.md §0.11'),
    # ---------------- E7 Qualidade
    item('B24', 'SCRUM-27', 'Como equipe, quero o plano de teste com requisitos relevantes e papéis do processo, para a entrega de Qualidade e Testes de 12/11',
         'E7', M, 'todas', 'RNF07', ['Plano segue o modelo da disciplina.', 'Cada requisito relevante liga-se a casos de teste.'],
         AN, 1, 'docs/07-testes/'),
    item('B25', 'SCRUM-28', 'Como equipe, quero casos de caixa preta com tabela de execução, para provar o comportamento por fora',
         'E7', M, 'todas', 'RNF07', ['Casos por requisito com entrada, saída esperada e resultado.', 'Tabela de execução atualizada a cada entrega.', 'Revisão por outra pessoa (por exemplo, o professor).'],
         AN, 3, 'docs/07-testes/caixa-preta-*.md (179 casos)', 'Falta a revisão por outra pessoa.'),
    item('B26', 'SCRUM-29', 'Como equipe, quero o diagrama UML de estados da dose e os casos de teste de estados e transições, para a entrega de 12/11',
         'E7', M, 'todas', 'RF04; RNF07', ['As 12 transições e as guardas estão cobertas por teste.', 'Transições inválidas respondem erro e preservam o estado.'],
         AN, 1, 'docs/03-uml/estados-dose.md; docs/07-testes/casos-teste-estados-dose.md'),
    item('B27', 'SCRUM-30', 'Como equipe, quero os testes automatizados em Jest 100% aprovados e com cobertura de 90%, para a entrega de 12/11',
         'E7', M, 'todas', 'RNF07', ['100% dos testes passam no pipeline.', 'Cobertura acima de 80% (exigida) e meta própria de 90%.', 'O nome do teste traz o ID do caso (CT-...).'],
         AN, 4, 'app 404 e API 552 testes; cobertura do app 95%'),
    item('B28', None, 'Como equipe, quero a verificação de segurança (OWASP) e uma carga leve, para mostrar que a API aguenta e está protegida',
         'E7', S, 'todas', 'RNF01, RNF02', ['Checklist OWASP Top 10 revisada.', 'Carga leve com 99% das requisições abaixo de 3 s.'],
         AN, 5, 'docs/21-seguranca-owasp-e-carga.md'),
    # ---------------- E1 Fundação e documentação
    item('B29', 'SCRUM-31', 'Como equipe, quero a modelagem UML (casos de uso, classes, sequência) e o DER, para documentar o sistema',
         'E1', M, 'todas', 'RNF06', ['Diagramas versionados em docs/03-uml.', 'DER coerente com as migrações do banco.'],
         AN, 1, 'docs/03-uml/'),
    item('B30', 'SCRUM-33', 'Como equipe, quero as decisões técnicas registradas em ADRs, para defender as escolhas na apresentação',
         'E1', M, 'todas', 'RNF06', ['Toda decisão relevante tem um ADR com contexto, decisão e consequências.', 'Índice de ADRs atualizado.'],
         AN, 1, 'docs/05-adrs/ (18 ADRs)'),
    item('B31', 'SCRUM-35', 'Como autora, quero a Documentação de Desenvolvimento (horas, atividades, reuniões, aprendizados e Scrum) mantida ao longo do projeto, para entregá-la em PDF no fim',
         'E1', M, 'autora', 'RNF06', ['Segue o modelo da disciplina e a ABNT.', 'Horas, datas de reunião e atividades são registradas pela autora, nunca inventadas.'],
         EA, 1, 'docs/09-documentacao-de-desenvolvimento.md', 'Depende dos registros da autora.'),
    item('B32', 'SCRUM-34', 'Como autora, quero a Documentação Técnica conforme o modelo da disciplina, para a entrega final',
         'E1', M, 'autora', 'RNF06', ['Tecnologias e versões, DER, APIs, serviços Azure, custos, testes, PLN e riscos.', 'Atualizada com o mapa de postos, o redesenho e o repositório público.', 'PDF gerado só na entrega.'],
         EA, 5, 'doctos/Documentacao_Tecnica.docx (local)'),
    item('B33', 'SCRUM-36', 'Como autora, quero a Documentação do Usuário em linguagem simples (passo a passo e perguntas frequentes), para quem vai usar o app',
         'E1', M, 'PE1, PE2, PE3', 'RNF04', ['Passo a passo das telas principais, com capturas de tela.', 'Perguntas frequentes e aviso de que não substitui a caderneta.'],
         AN, 6, 'doctos/Documentacao_do_Usuario.docx (local)', 'Capturas de tela incluídas em 10/10/2026; falta a revisão da autora.'),
    item('B34', 'SCRUM-37', 'Como autora, quero o panfleto A4 do projeto para a mostra, para apresentar o app ao público',
         'E1', S, 'todas', '', ['Cabe em uma folha A4 e usa a identidade visual.', 'Traz a proposta, os ODS 3 e 10 e como acessar.'],
         EA, 6, 'doctos/Panfleto.docx (local)'),
    item('B35', None, 'Como autora, quero o roteiro de demonstração e a apresentação final, para defender o projeto em 19/11',
         'E1', M, 'autora', '', ['Roteiro cronometrado com o caminho feliz de cada persona.', 'Slides (ou equivalente) com problema, solução, arquitetura, testes e custos.'],
         AN, 6, 'docs/20-roteiro-de-demonstracao.md', 'Roteiro e slides prontos (doctos/Apresentacao.html); falta ensaiar.'),
    item('B36', None, 'Como autora, quero empacotar a entrega (PDFs das três documentações, panfleto e zip do repositório), para entregar em 19/11',
         'E1', M, 'autora', '', ['PDFs convertidos do Word só no momento da entrega.', 'Zip do repositório sem segredos nem arquivos gerados.'],
         EA, 6),
    item('B38', None, 'Como autora, quero registrar as decisões sobre a licença dos dados dos postos, o uso de Jest no lugar de JUnit e as datas de entrega, para defender as escolhas na apresentação',
         'E1', S, 'autora', 'RNF07', ['Decisão de manter o Jest registrada no CLAUDE.md §14, sem confirmação do professor.', 'Licença dos dados dos postos (CC BY-SemDerivações 3.0) e a limpeza de nomes registradas como premissa no ADR-018.', 'Entregas de 12/11, 16/11 e 19/11 mantidas como estão; a data de Computação em Nuvem II segue em aberto.'],
         AN, 3, 'CLAUDE.md §14; ADR-018', 'A autora decidiu não consultar o professor sobre esses pontos.'),
    item('B39', None, 'Como equipe, quero revisar o dataset do chatbot e o texto do termo de consentimento com outra pessoa, para garantir segurança e clareza',
         'E7', S, 'todas', 'RNF03, RNF10', ['Dataset revisado manualmente, sem dados pessoais.', 'Termo e política validados por quem entende de LGPD (ou pelo professor).'],
         AF, 4),
    item('B40', None, 'Como equipe, quero testar o app em celulares reais (Android e iOS) e com leitor de tela, para achar o que o emulador não mostra',
         'E7', S, 'PE2', 'RNF04, RNF09', ['Mapa, localização, voz, lembretes e ligações testados em ao menos um Android e um iOS.', 'Leitor de tela percorre as telas principais.', 'Defeitos viram itens com prioridade.'],
         AF, 5, '', 'A autora fará o teste nos aparelhos depois.'),
    # ---------------- E9 Experiência e design
    item('B41', 'SCRUM-32', 'Como equipe, quero o design system (cores, fontes, layout) para mobile e web, para o app ter identidade e ser acessível',
         'E9', M, 'todas', 'RNF04', ['Tokens com contraste WCAG 2.1 AA nos três temas.', 'Estados nunca só pela cor; alvos de toque de 48 dp.', 'Documentação do porquê das escolhas (docs/22).'],
         EA, 1, 'docs/04-design-system.md; docs/22-identidade-visual.md', 'Figma ainda na versão 1 (ver B44).'),
    item('B42', None, 'Como usuária, quero um visual bonito e dinâmico, com telas próprias para web e celular, para gostar de usar o app',
         'E9', S, 'PE1, PE3', 'RNF04, RNF09', ['Navegação por barra inferior no celular e lateral no computador.', 'Telas fiéis ao protótipo (Doses, Família, Histórico, Conta, apresentação, Entrar e Criar conta).', 'Efeitos de passar o mouse, clicar e entrada de telas, parados com "Reduzir movimento".'],
         AN, 6, 'PRs #65 a #78'),
    item('B43', None, 'Como usuária, quero aumentar o tamanho do texto e reduzir o movimento, para usar o app com conforto',
         'E9', S, 'PE2', 'RNF04', ['Tamanho do texto Normal, Grande e Maior na Conta.', 'Movimento em três modos na Conta: Animar sempre (padrão), Seguir o aparelho e Reduzir movimento; o tema Alto contraste sempre para.'],
         AN, 6, 'PR #75'),
    item('B44', None, 'Como equipe, quero o arquivo do Figma atualizado para o design system v2, para ter o protótipo igual ao app',
         'E9', C, 'autora', 'RNF04', ['Variáveis, medidas, estilos de texto e sombras na versão 2 (arquivo do Figma, ver docs/04-design-system.md §8).', 'Componentes e telas atualizados.'],
         AN, 6, 'docs/04-design-system.md §8', 'Figma na versão 2 em 20/10/2026: 31 telas e 16 componentes com variantes. As telas e componentes "v1 ·" já foram apagados pela autora; as telas ainda não usam as instâncias dos componentes.'),
    item('B45', None, 'Como usuária de tablet, quero uma tela pensada para 600 a 1023 px, para não usar a versão do celular esticada',
         'E9', C, 'PE1', 'RNF04, RNF09', ['Barra lateral compacta e grade de duas colunas validadas.', 'Sem texto cortado em 200%.'],
         AN, 6, '', 'Conferido em 820 px (barra lateral compacta, sem rolagem horizontal); falta olhar em tablet real.'),
    item('B46', None, 'Como usuária, quero animações extras (inclinação 3D, pessoas em camadas na apresentação, painel e folha animados), para uma experiência mais viva',
         'E9', C, 'PE1', 'RNF04', ['Inclinação em até 10 graus, só na apresentação e em Entrar.', 'Na apresentação, fotos de pessoas fictícias em camadas que respondem ao mouse.', '"Animar sempre" é o padrão; tudo para com "Reduzir movimento" e no Alto contraste.'],
         EA, 1, 'PRs #138, #140, #141 e #143', 'Faltam o painel lateral e a folha animados (opcional).'),
    item('B47', None, 'Como usuária, quero o ícone do app e o da aba do navegador com a marca, para reconhecer o app',
         'E9', C, 'todas', '', ['Ícone iOS e Android (adaptativo e monocromático) e favicon configurados.', 'Tela de abertura (splash) com a marca.'],
         AN, 6, 'PR #79', 'Falta conferir o ícone e a tela de abertura em aparelho.'),
    item('B49', None, 'Como equipe, quero testes de ponta a ponta e a verificação automática de acessibilidade rodando no pipeline, para provar que os fluxos críticos e o WCAG 2.1 AA continuam valendo a cada mudança',
         'E7', S, 'PE1, PE2', 'RF01, RF04, RF07, RF09; RNF04',
         ['Fluxos de cadastro, consentimento, pessoa, dose, entrar e assistente automatizados no navegador (Playwright).', 'axe-core sem violações graves nas telas de antes do login, nos temas claro e escuro.', 'Roda no CI depois do build e guarda o relatório.'],
         AN, 1, 'docs/07-testes/ponta-a-ponta-e-acessibilidade.md; apps/mobile/e2e/',
         'Roda só na web e com API falsa; celular e leitor de tela seguem manuais (ver B40).'),
    item('B50', None, 'Como equipe, quero um painel visual com as métricas do chatbot (acurácia, F1 por intenção, matriz de confusão e limiar), para mostrar e defender a avaliação do PLN em 16/11',
         'E6', S, 'autora', 'RF07',
         ['Página única com acurácia, F1 macro, F1 por intenção, matriz de confusão, curva do limiar e erros.', 'Gerada pelo mesmo comando da avaliação, com as versões fixadas das bibliotecas.'],
         AN, 1, 'PR #144; docs/07-testes/painel-pln.html'),
    item('B51', None, 'Como usuária, quero instalar o app web no computador e no celular, para abrir com um toque e ter o ícone da marca',
         'E9', C, 'PE1, PE2', 'RNF04, RNF09',
         ['Manifesto com nome, ícones (comuns e mascaráveis), tema e atalhos.', 'O Chrome não aponta erro de instalação.', 'Sem service worker: o uso offline segue fora do escopo.'],
         AN, 1, 'PR #145; docs/25-app-instalavel.md', 'Falta instalar em celular físico e no iOS (ver B40).'),
    item('B52', None, 'Como usuária, quero que adicionar pessoa, adicionar dose, editar e abrir uma dose apareçam em uma janela por cima da tela, para não perder o lugar onde eu estava',
         'E9', S, 'PE1, PE2, PE3', 'RNF04, RNF09',
         ['Adicionar pessoa, editar pessoa, adicionar dose e detalhe da dose abrem em janela (folha no celular, cartão centralizado na web).', 'Fecha pelo botão, tocando no véu e com Esc na web; sem histórico, volta ao início.', 'Papel de diálogo e nome igual ao título; a entrada para com "Reduzir movimento".'],
         AN, 3, 'apps/mobile/src/components/janela-modal.tsx; CT-APP-MOD*'),
    item('B53', None, 'Como usuária que gostou do app, quero apoiar o projeto com uma doação por Pix, para ajudar a mantê-lo no ar',
         'E9', C, 'PE1', 'RNF03',
         ['Tela "Apoiar o projeto" com valor sugerido, QR e Pix copia e cola gerados no aparelho (BR Code).', 'Nenhum dado de pagamento passa pelo app nem pela API; sem gateway.', 'Aviso claro de que a doação é voluntária e não dá acesso a nada.'],
         AN, 3, 'ADR-021; CT-APP-PIX*; lib/pix.ts, features/donate', 'Testado em celular pela autora em 23/10/2026 (relato: tudo funcionou). Chave Pix em variáveis do repositório (PIX_KEY, PIX_NAME, PIX_CITY).'),
    item('B54', None, 'Como usuária, quero ter uma foto de perfil, para reconhecer rápido a minha conta',
         'E9', C, 'PE1, PE3', 'RNF03',
         ['Escolher ou tirar a foto, reduzida no aparelho antes de enviar.', 'Guardada em contêiner privado do Azure Blob Storage, com acesso por endereço temporário.', 'Excluir a conta apaga a foto; o termo de privacidade cita a foto.'],
         AN, 3, 'ADR-020; CT-FOTO-*, CT-APP-FOTO*; GET, PUT e DELETE /account/photo', 'Falta testar a câmera e a galeria em celular físico e o Blob Storage real (hoje só o Azurite e o teste com mock).'),
    item('B55', None, 'Como usuária do app no celular, quero fotografar a caderneta ou um comprovante e ver as doses lidas, para cadastrar sem digitar',
         'E9', C, 'PE1, PE3', 'RF04; RNF03',
         ['Só no app (Android e iOS); na web o recurso não aparece.', 'O texto é lido no aparelho (OCR com ML Kit) e a foto não sai do celular.', 'As doses encontradas aparecem para conferência e só são salvas depois da confirmação da pessoa.'],
         AN, 3, 'ADR-022; CT-APP-OCR*; lib/ler-caderneta.ts, lib/ler-documento.ts, doses/foto-documento-screen', 'Testado em celular pela autora em 23/10/2026 (relato: tudo funcionou). Exige o app instalado (development build); não roda no Expo Go.'),
    item('B56', None, 'Como usuária, quero que a primeira tela seja pensada para onde eu abro o app (site no computador, site no celular ou app instalado), para ter a melhor experiência em cada um',
         'E9', S, 'PE1, PE2, PE3', 'RNF04, RNF09',
         ['Site no computador: página completa com o mosaico de peças, cada uma com uma animação própria ao passar o mouse.', 'Site no celular: página compacta, com o mosaico em 2 colunas, carrossel de personas, cartão de como instalar e botão Criar conta fixo.', 'App instalado (Android, iOS ou site instalado): abertura enxuta com "Criar conta" e "Já tenho conta".', 'Os cartões da aba Conta têm a mesma altura em cada linha.', 'O app instala no Android com o ícone, a splash e o nome do projeto (pacote br.edu.fatec.vacinaemdia).'],
         AN, 3, 'apps/mobile/src/lib/ambiente.ts; CT-APP-AMB01, CT-APP-L01 a L05; README (rodar no Android)'),
    item('B57', None, 'Como equipe, quero que o APK do app seja gerado e publicado nas Releases do GitHub por um workflow, para qualquer pessoa instalar o app no Android sem montar o ambiente',
         'E9', S, 'PE1, PE2, PE3', 'RNF08, RNF09',
         ['Push na main atualiza a pré-release apk-latest; uma tag v* cria uma release fixa.', 'O APK é compilado apontando para a API publicada e o workflow falha se o endereço não estiver dentro do pacote.', 'O arquivo vem com o hash SHA-256 e a página explica como instalar.'],
         AN, 3, '.github/workflows/apk.yml; docs/26-apk-no-github-releases.md', 'Assinado com a chave de depuração: instala direto, mas não serve para a Play Store.'),
    item('B58', None, 'Como equipe, quero comparar as técnicas de PLN das aulas (Bag-of-Words, TF-IDF, Naive Bayes, KNN, Regressão Logística, stopwords e stemming) com as do projeto e acrescentar embeddings à busca, para defender as escolhas e fortalecer o sistema de busca semântica',
         'E6', M, 'PE1, PE2', 'RF06, RF07', ['Relatório com os números das técnicas das aulas sobre o mesmo teste separado, com as limitações.', 'Busca com embeddings em português, medida nas mesmas consultas, sem IA generativa e dentro da memória da Function.', 'Decisão registrada em ADR e custo conferido.'],
         AN, 3, 'docs/07-testes/comparacao-pln.md; docs/07-testes/avaliacao-busca-semantica.md; docs/05-adrs/ADR-023-embeddings-avaliados-e-nao-adotados-na-busca.md', 'Os embeddings (GloVe 50d do NILC) foram aplicados e medidos, mas não melhoraram a busca; ficam desligados (ADR-023).'),
    item('B59', None, 'Como usuária, quero ver as notícias recentes de saúde e vacinação do Ministério da Saúde, para me manter informada sem sair do app',
         'E9', S, 'PE1, PE3', 'RNF06',
         ['Mostra título, data e link das notícias mais recentes do feed oficial, com a etiqueta Vacinação quando o título cita vacina.', 'Não guarda nem resume o texto, cita a fonte e avisa que não é orientação médica.', 'Se o feed falhar, o cartão some e o app segue normal; nada do usuário é enviado ao feed.'],
         AN, 3, 'docs/05-adrs/ADR-024-novidades-de-saude-do-feed-do-ministerio.md; GET /api/news', 'Fonte única por enquanto (Ministério da Saúde); Butantan bloqueia leitura automática.'),
    item('B60', None, 'Como usuária, quero ver a situação das vacinas da família em gráficos, para entender num relance o que já foi tomado, o que está atrasado e o que vem pela frente',
         'E9', S, 'PE1, PE3', 'RNF06',
         ['Mostra a cobertura, uma rosca de doses por estado, barras por pessoa, doses aplicadas nos últimos 12 meses e previstas nos próximos 6.', 'Dá para ver a família toda ou uma pessoa; cada gráfico tem rótulo de texto para leitor de tela e há uma tabela com os mesmos números.', 'Os números vêm das doses cadastradas, calculadas no aparelho, sem biblioteca nova.'],
         AN, 3, 'apps/mobile/src/features/charts; apps/mobile/src/lib/estatisticas.ts', 'Gráficos desenhados com react-native-svg e Views (sem biblioteca de gráficos). Atalho no Histórico.'),
    item('B61', None, 'Como usuária, quero que o assistente consulte a minha conta e execute comandos (adicionar pessoa, registrar e agendar dose, abrir telas) e explique qualquer recurso do app, para resolver tudo conversando, sem perder o controle dos meus dados',
         'E6', M, 'PE1, PE2, PE3', 'RF06, RF07', ['Responde com os dados de quem está logado: família, doses atrasadas, próxima dose, resumo, lembretes e conta.', 'Adiciona pessoa, registra e agenda dose por comando, sempre com Confirmar e Cancelar; nunca exclui, cancela nem troca e-mail ou senha.', 'Nenhum dado da conta vai ao serviço de PLN; segurança de saúde vem antes de qualquer comando; F1 macro do classificador continua acima de 0,85.'],
         AN, 3, 'docs/05-adrs/ADR-025-assistente-com-poder-sobre-a-conta.md; docs/07-testes/avaliacao-chatbot.md', 'Dataset de 20 para 39 intenções (1.060 frases); limiar de confiança de 0,40 para 0,30.'),
    item('B62', None, 'Como equipe, quero um endereço mais bonito para o site, sem pagar nada, para apresentar e divulgar o app com um link fácil de lembrar',
         'E2', S, 'PE1, PE2, PE3', 'RNF08', ['Há um domínio gratuito (pacote de estudante ou subdomínio gratuito) apontado para o Static Web Apps, com HTTPS.', 'CORS, e-mail de redefinição de senha, mapa, QR e documentos usam o novo endereço; o antigo continua funcionando.'],
         AF, 3, 'docs/27-dominio-proprio.md', 'Pesquisado; falta o autor conseguir o domínio (conta no GitHub Education ou PR no is-a.dev, que pede texto escrito por pessoa).'),
    item('B63', None, 'Como equipe, quero aplicar ao projeto as estratégias de teste vistas nas aulas, para defender a qualidade na entrega e achar o que os testes automáticos não pegam',
         'E7', S, 'todas', 'RNF07',
         ['Há projeto de casos de caixa branca (instruções, decisões, condições, caminhos e fluxo de dados) para funções críticas, com a cobertura medida.', 'Há charters de teste exploratório com HICCUPPS, prontos para o autor executar.', 'O plano de teste descreve a estratégia de regressão, a análise de impacto e os ambientes de teste.'],
         AN, 3, 'docs/07-testes/caixa-branca.md; docs/07-testes/testes-exploratorios.md; docs/07-testes/plano-de-teste.md (seções 4.5 e 4.6)', 'Os charters não foram executados (cabe ao autor). Não há ambiente de homologação. Coleção Postman, testes por pares e aleatórios ficaram para depois.'),
    item('B64', None, 'Como equipe, quero uma coleção de testes de API no Postman e testes por combinação de pares e aleatórios, para demonstrar a automação de testes de API e a robustez do projeto',
         'E7', S, 'todas', 'RNF07', ['A coleção cobre conta, família, doses, assistente, lembretes e exclusão de conta, com testes pm.test e ambientes local e nuvem.', 'Testes por pares e aleatórios (semente fixa) passam no CI.'],
         AN, 3, 'postman/; docs/07-testes/api-postman.md; docs/07-testes/pares-e-aleatorios.md', 'Apresentada em aula. No Docker local, a exclusão de conta e a foto de perfil falham por causa do Azurite; ainda não há item para o conserto definitivo.'),
    item('B65', None, 'Como equipe, quero casos de teste, plano e execução registrados no GitHub Projects, ligados aos itens do backlog, para ter a rastreabilidade que o Jira com Xray dava',
         'E7', S, 'todas', 'RNF07', ['Há ao menos 5 casos de teste (com passos, dados e resultado esperado), um plano de testes e uma execução com resultado, como issues ligadas aos itens do backlog.', 'Há um relatório de cobertura de requisitos por testes.'],
         AN, 3, 'docs/07-testes/gestao-de-testes-github.md', 'Equivale ao Jira com Xray da aula. A atividade da aula em si foi feita no Jira (B68). A professora precisa ser adicionada ao projeto pela autora (é preciso o usuário do GitHub dela).'),
    item('B66', None, 'Como equipe, quero cada item do backlog com responsável, data de finalização, peso e tempo, e o repositório sem arquivos obsoletos, para prestar contas da sprint',
         'E1', S, 'todas', 'RNF07', ['Os itens do projeto têm responsável, data e hora da última entrega, peso, tempo e PRs, calculados dos PRs mesclados.', 'Documentos e arquivos obsoletos ou temporários foram removidos.'],
         AN, 3, 'scripts/backlog-metricas.mjs; docs/backlog/metricas.json; scripts/backlog-github.mjs', 'O tempo é uma estimativa de trabalho em sessão (autor e agente), não as horas da Documentação de Desenvolvimento, que são da autora.'),
    item('B67', None, 'Como equipe, quero automatizar cenários de teste do app pelo navegador com Robot Framework, para cumprir a atividade de Qualidade e Testes e ter evidência de regressão',
         'E7', S, 'todas', 'RNF07', ['Há ao menos um cenário, que não seja o de login, automatizado na estrutura do guia da professora (tests, resources, variables, results).', 'Os cenários passam e geram report.html, log.html e output.xml; a senha da conta de teste não fica no repositório.'],
         AN, 5, 'testes-robot/', 'Dois cenários (cadastro com senhas diferentes e adicionar membro da família), rodados no Chrome contra o app publicado. Não rodam no CI; o segundo cria uma pessoa fictícia na conta de teste a cada execução.'),
    item('B68', None, 'Como equipe, quero casos de teste, plano e execução no Jira com Xray, para cumprir a atividade da aula de gerenciamento de testes',
         'E7', S, 'todas', 'RNF07', ['O projeto no Jira tem ao menos 5 testes do Xray, um Test Plan e uma Test Execution, com a professora e o grupo adicionados.', 'Os testes foram executados e os relatórios foram anexados na tarefa do Teams.'],
         AN, 5, 'Jira vacinaemdia.atlassian.net: SCRUM-41 a SCRUM-48', 'Feito só para a atividade; o backlog segue no GitHub Projects (B65). A execução (PASS ou FAIL) e o envio dos relatórios são do autor.'),
    # ---------------- Pedidos de 10/11/2026
    item('B69', None, 'Como mãe, quero cadastrar uma vacina que se repete (todo ano, a cada 6 meses, a cada N dias, semanas, meses ou anos) e receber o aviso antes de cada repetição, para não esquecer as que tomo de tempos em tempos',
         'E5', S, 'PE1, PE3', 'RF04, RF05; RNF01',
         ['Ao criar a dose avulsa, a pessoa escolhe a periodicidade (dia, semana, mês ou ano, a cada N) e, se quiser, quando termina (data ou número de repetições).', 'Ao aplicar a dose, a próxima nasce Pendente; a pessoa escolhe se a contagem parte da data da aplicação ou da data prevista.', 'Mês curto é tratado (31/01 mais 1 mês dá 28/02).', 'Cancelar vale só para aquela dose ou para a série toda.', 'Dá para escolher quantos dias antes avisar, por dose.', 'As 12 transições do ciclo de vida não mudam.', 'No calendário oficial, só as linhas cujo texto oficial já diz a periodicidade ganham recorrência.'],
         EA, 6, 'PRs #227 e #229; docs/05-adrs/ADR-027; CT-REC-*', 'Decisões do autor (10/11/2026): as duas formas de contar ficam disponíveis; seguir a ordem proposta. A periodicidade oficial vem só de texto oficial; nada de memória. Feito em 10/11/2026 para influenza do idoso, covid do idoso e influenza da criança; dT e gestante ficam de fora (ADR-027).'),
    item('B70', None, 'Como mãe, quero receber avisos de dose no celular, mesmo sem abrir o app, para não depender só do e-mail',
         'E5', S, 'PE1, PE2, PE3', 'RF05; RNF03, RNF05',
         ['O app agenda notificações locais para doses atrasadas, de hoje e dos próximos dias, no horário que a pessoa escolher.', 'O aviso traz só quantidades, sem nome de pessoa nem de vacina, porque aparece na tela bloqueada.', 'E-mail e aviso no aparelho podem ser ligados e desligados separadamente na Conta.', 'Os avisos são reagendados quando as doses mudam.', 'Sem permissão do sistema, o app explica e segue funcionando.'],
         EA, 6, 'PR #230; docs/05-adrs/ADR-028; CT-AVISO-*', 'Só Android e iOS; não há notificação local na web. Não depende de servidor, credencial nem custo. Avisos não sabem de mudanças feitas em outro aparelho até o app abrir (por isso o B71).'),
    item('B71', None, 'Como cuidadora, quero ser avisada no navegador e no celular quando outro responsável mudar uma dose, e ter lembretes também na versão web, para acompanhar a família',
         'E5', C, 'PE3', 'RF05, RF12; RNF02, RNF03',
         ['A web instalada (PWA) recebe notificação com service worker e chaves VAPID guardadas como segredo.', 'As assinaturas ficam no banco, vinculadas à conta, e saem junto com a exclusão da conta.', 'A permissão é pedida por um gesto da pessoa.', 'Push nativo (FCM e APNs) só entra se for aprovado, porque exige credenciais e build próprios.'],
         AF, None, '', 'No iPhone só funciona com o app instalado na tela de início (iOS 16.4 ou mais; confirmar na documentação da Apple). Depende do B15 para fazer sentido. Hoje não há service worker (decisão do docs/25).'),
    item('B72', None, 'Como equipe, quero ser avisada quando o calendário oficial do Ministério da Saúde mudar, para atualizar os dados com revisão e sem baixar à mão',
         'E4', S, 'todas', 'RNF10',
         ['Uma função agendada confere, em endereços fixos oficiais, se as páginas e os arquivos do calendário mudaram (por hash).', 'Quando mudar, a equipe recebe um aviso; a transcrição continua em PR, com revisão (nada de dado vacinal publicado sem conferência).', 'O app mostra a versão do calendário e a data da última verificação.', 'Nada do usuário vai às fontes oficiais.'],
         EA, None, '', 'Não há API nem dado aberto estruturado do calendário; o oficial é PDF e página do PNI. Acesso de rede a partir do Brasil confirmado em 10/11/2026 (docs/28); a partir da Azure confirmado em 12/11/2026 com o POST /api/calendar/watch/check (5 arquivos iguais, 0 falhas; o Butantan, ao contrário, bloqueou a Function, ADR-024). Decisão no ADR-030. O app mostra a data da última verificação no rodapé da fonte.'),
    item('B73', None, 'Como tutora, quero cadastrar meus animais de estimação e registrar as vacinas deles, com repetição anual, para cuidar deles no mesmo lugar',
         'E4', C, 'PE1, PE3', 'RF02, RF04',
         ['Há um tipo de membro "animal" (espécie e nascimento aproximado), sem gestação, parentesco humano nem calendário do PNI.', 'As vacinas são digitadas pela pessoa (dose avulsa com recorrência); só entra modelo pronto (por exemplo, antirrábica) com fonte citada.', 'O app deixa claro que o calendário de animais é definido pelo veterinário.'],
         EA, None, '', 'Fora do escopo original (CLAUDE.md §3); aprovado pelo autor em 10/11/2026 para quando for possível. Não achei calendário oficial nacional para animais: só a antirrábica aparece como obrigatória, em fontes estaduais e municipais. Depende do B69.'),
    item('B74', None, 'Como viajante, quero saber que vacinas considerar para o meu destino e a data da viagem, e ver o que já tenho no histórico, para me preparar com antecedência',
         'E4', C, 'PE1, PE3', 'RF03; RNF10',
         ['A pessoa informa destino (no Brasil ou no exterior) e mês; o app mostra o que o histórico dela já tem e as recomendações cadastradas, com fonte e data.', 'É um checklist, não um oráculo: sempre manda procurar um serviço de saúde do viajante e linka as fontes oficiais.', 'A tabela de recomendações é preenchida pelo autor a partir de fonte oficial, versionada, com fonte e data.', 'Sem orientação médica individual.'],
         EA, None, '', 'Não consegui confirmar lista atual de áreas nem exigência para o Nordeste (página do Ministério sobre febre amarela não trata de viagem interna; a da Anvisa sobre o CIVP não abriu). O autor valida cada linha da tabela.'),
    item('B75', None, 'Como usuária, quero ver, no detalhe da dose, informações da vacina (tipo, composição, reações comuns e quem deve conversar com um profissional antes), para me informar',
         'E4', S, 'PE1, PE2, PE3', 'RF03, RF07; RNF10',
         ['Cada vacina do calendário tem uma ficha com tipo, composição, reações comuns, contraindicações e precauções, com fonte (bula ou manual do Ministério) e data.', 'A ficha aparece em "Sobre esta vacina" com o aviso de que não substitui o profissional.', 'O app não cruza alergias cadastradas com a bula para dizer se a pessoa pode ou não tomar (isso seria orientação médica individual).', 'O chatbot responde sobre reações comuns com respostas curadas, e o F1 é reavaliado.'],
         EA, None, '', 'Não achei API oficial documentada do bulário da Anvisa; o caminho é transcrição curada, feita ou conferida pelo autor. Compartilha com o B74 o mecanismo de dado clínico versionado com fonte e data.'),
    item('B76', None, 'Como equipe, quero um ambiente reserva no Google Cloud, pronto e sem custo, para a apresentação não depender só da Azure',
         'E2', S, 'todas', '',
         ['O app web, a API e o PLN rodam no Cloud Run, com os dados no Firestore, a partir das mesmas imagens da Azure.', 'O custo fica em zero (teste gratuito de US$ 300 e cotas gratuitas), com no máximo 2 instâncias por serviço e alerta de orçamento.', 'Há scripts para implantar, ligar, desligar e conferir o ambiente sem senha, e um roteiro em docs/26.', 'O Firestore passa nos mesmos testes de contrato dos outros bancos, no CI.'],
         EA, 6, 'ADR-035; docs/26-contingencia-google-cloud.md; PRs #261 a #265; CT-GCP-*', 'Implantado em 16/11/2026 e dormindo (0 instâncias). Em 17/11/2026 virou a produção (B79, ADR-038): os créditos da Azure acabaram. Falta a autora entrar com a conta de demonstração e ensaiar ligar e desligar. Os dados do Google começam vazios (não copia o Azure SQL). A voz passou ao Google no B80.'),
    item('B77', None, 'Como usuária, quero um app com o visual mais claro, bonito e fácil de usar, mantendo a acessibilidade, para achar e fazer o que preciso com poucos toques',
         'E9', S, 'PE1, PE2, PE3', 'RNF04, RNF09',
         ['Todas as telas usam os componentes do design system v3 (cartão, botão com hierarquia, selo, chip, resumo, cabeçalho, janela).', 'A barra inferior tem o microfone do assistente no centro e o balão flutuante deixou de existir.', 'Cor, fonte e espaçamento só por token, com regra de lint que reprova hexadecimal e tamanho de fonte avulso.', 'Texto longo segue a regra do ADR-036: nome da vacina, estado, datas e erros quebram; e-mail, nome em ficha e endereço usam reticências, desligadas com texto Grande ou Maior.', 'Passa a checagem de acessibilidade nos três temas e a 200% de texto, sem rolagem horizontal.', 'Capturas e documentações atualizadas.'],
         EA, 6, 'ADR-036; docs/04-design-system.md seção 10; PRs #276 a #284 e o de fechamento; CT-UI-16 a 23, CT-LAY-27 a 30, CT-APP-K13 a K19, CT-E2E-A11Y-L e CT-E2E-A11Y-R', 'Protótipo aprovado em 16/11/2026 (quadro "Vacina em Dia: novo design", no Claude). Decisão do autor: começar já, antes da entrega de 19/11. As capturas das documentações precisam ser refeitas no PR 9.'),
    item('B78', None, 'Como tutora, quero colocar a foto de cada pessoa da família, para reconhecê-las rápido na lista',
         'E4', C, 'PE1, PE3', 'RF02; RNF02',
         ['Cada pessoa pode ter uma foto opcional, guardada só para a família e apagada com a pessoa ou com a conta.', 'Dado de criança exige o mesmo consentimento do responsável já pedido no cadastro.', 'O armazenamento segue o da foto de perfil (B54).'],
         AF, None, '', 'Fora do redesenho (B77): o protótipo mostra fotos, mas hoje só existe a foto de perfil da conta. Pede decisão do autor sobre LGPD antes de começar.'),
    item('B79', None, 'Como equipe, quero a produção no Google Cloud, com deploy automático e custo controlado, porque os créditos da Azure acabaram',
         'E2', M, 'todas', 'RNF05, RNF09',
         ['Cada merge na main constrói as imagens e publica API, PLN e app web no Cloud Run, com login federado do GitHub e sem chave guardada.', 'O teste de fumaça confere os três serviços depois do deploy.', 'Há dois alertas de orçamento (R$ 5 líquido e R$ 50 bruto) e limpeza das imagens antigas.', 'A documentação explica o motivo da saída, o que pesou no orçamento da Azure e o caminho AWS, Azure e Google Cloud.'],
         EA, 6, 'ADR-038; docs/29-migracao-azure-para-google-cloud.md; PRs #341 a #346', 'Deploy automático verde em 17/11/2026. Falta o autor informar o valor gasto na Azure e a estimativa da calculadora do Google, e ensaiar o ambiente com a conta de demonstração.'),
    item('B80', None, 'Como usuária, quero falar a pergunta ao assistente também na nuvem nova, para continuar usando a voz sem custo',
         'E6', M, 'PE2', 'RF06; RNF01, RNF05',
         ['A voz usa o Google Cloud Speech-to-Text (API V1), sem chave guardada.', 'Um teto mensal de 50 minutos de áudio mantém o uso na faixa gratuita; acima dele a voz responde indisponível e a pessoa digita.', 'O áudio não é guardado.'],
         EA, 6, 'ADR-038; apps/api/src/clients/google-speech-client.ts; PR #344; CT-VOZ-01 a CT-VOZ-14', 'Preços conferidos na página do Google em 17/11/2026. Falta uma chamada real com áudio, que depende da conta de demonstração.'),
    item('B81', None, 'Como visitante, quero uma página de apresentação que conte a história de uma família conforme eu rolo, para entender o app sem perder a leitura fácil',
         'E9', S, 'PE1, PE2, PE3', 'RNF04, RNF09',
         ['Parte 1A: o título e a abertura entram em sequência e, no computador com mouse, foto e enfeites ganham profundidade.', 'Parte 1B: os capítulos de Para quem é acompanham a rolagem, com marcador de progresso clicável.', 'Partes 1C e 1D (se houver tempo): recursos entram em sequência; privacidade e faixa final ganham destaque.', 'Com Reduzir movimento ou Alto contraste tudo fica parado e completo; os efeitos de mouse são só decoração e não há mudança na rolagem do navegador.', 'Sem dependência nova.'],
         EA, None, '', 'Proposta aprovada em 29/11/2026.'),
    # ---------------- E3 futuros
    item('B48', None, 'Como usuária, quero confirmar meu e-mail ao me cadastrar, para ninguém usar o meu endereço',
         'E3', W, 'PE1', 'RNF02', ['O cadastro só vale depois de clicar no link do e-mail.'],
         AF, None, '', 'Não existe hoje; decidir depois da entrega.'),
]

REMOVER = [
    ('SCRUM-4', 'Subtarefa 2.1', 'Item de exemplo criado com o projeto, sem relação com o backlog (não migrado).'),
]


def main():
    pasta = os.path.dirname(os.path.abspath(__file__))
    for it in ITENS:
        it['curto'] = CURTOS[it['id']]
    dados = {'epicos': EPICOS, 'sprints': SPRINTS, 'itens': ITENS, 'remover': REMOVER}
    with open(os.path.join(pasta, 'itens.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
        f.write('\n')
    nomes = {e[0]: e[1] for e in EPICOS}
    linhas = [
        '# Vacina em Dia: backlog do produto',
        '',
        'Backlog organizado em épicos, com prioridade (MoSCoW), critérios de aceite, requisitos e personas de cada item. Gerado de `docs/backlog/dados.py` (rode `python docs/backlog/dados.py` depois de editar). A versão viva fica no projeto "proj-vacina-em-dia" do GitHub Projects, que substitui o Jira; a ligação problema, requisito e item está em `docs/23-do-problema-ao-backlog.md`.',
        '',
        '**Convenção de estados (professor):** A fazer, Em andamento, Em análise (terminou dentro da data da sprint) e Concluído (só depois de analisado na reunião de encerramento da sprint). Os itens Concluídos foram marcados por decisão da autora em 23/10/2026, só os que têm prova (PR mesclado com o CI verde e, onde cabia, teste dela em celular); os demais seguem em Em análise ou antes. **Prioridade (MoSCoW):** Must (deve), Should (deveria), Could (poderia) e Won\'t (não agora). As prioridades são uma proposta a ser confirmada pela autora.',
        '',
        '| Sprint | Período |', '|---|---|',
    ]
    for n, (nome, per) in SPRINTS.items():
        linhas.append('| %s | %s |' % (nome, per))
    for eid, enome, ejira in EPICOS:
        linhas += ['', '## %s %s%s' % (eid, enome, ' (%s)' % ejira if ejira else ''), '']
        linhas += ['| ID | Jira | Item | Prioridade | Estado | Sprint |', '|---|---|---|---|---|---|']
        for it in [i for i in ITENS if i['epico'] == eid]:
            sprint = SPRINTS[it['sprint']][0] if it['sprint'] else '-'
            linhas.append('| %s | %s | %s | %s | %s | %s |' % (it['id'], it['jira'] or 'novo', it['titulo'].replace('|', '/'), it['prioridade'], it['estado'], sprint))
        for it in [i for i in ITENS if i['epico'] == eid]:
            linhas += ['', '**%s** (%s; requisitos: %s)' % (it['id'], it['personas'] or '-', it['requisitos'] or '-'), '']
            linhas += ['- ' + c for c in it['criterios']]
            if it['evidencia']:
                linhas.append('- Evidência: ' + it['evidencia'])
            if it['nota']:
                linhas.append('- Atenção: ' + it['nota'])
    linhas += ['', '## Não migrados do Jira', '']
    for k, t, why in REMOVER:
        linhas.append('- %s "%s": %s' % (k, t, why))
    with open(os.path.join(pasta, '..', '24-backlog.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(linhas) + '\n')
    print(len(ITENS), 'itens')


if __name__ == '__main__':
    main()
