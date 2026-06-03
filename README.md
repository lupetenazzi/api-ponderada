# Atividade Ponderada 3 - API

A atividade ponderada consistia em construir uma API para trabalhar com as figurinhas da copa do mundo 2026, utilizando os conceitos de Clean Code aprendidos em aula. Dentro dos conceitos principais do Clean Code, temos as 3 camadas: Camada de Aplicação (Handler), Camada de Negócios (Service) e a Camada de Dados (Repository), essa última sendo a camada de conexão com o banco de dados criado para a atividade em SQLite


## Tecnologias Utilizadas

Durante o desenvolvimento foram utilizadas as seguintes tecnologias:

- Python
- Flask
- SQLite

Optei por utilizar Python por ser a linguagem com a qual eu tenho maior familiaridade atualmente, permitindo focar mais nos conceitos de arquitetura e organização do código, seguindo os princípios do Clean Code.

O Flask foi escolhido por ser um framework simples para construção de APIs REST, e também de alta faamiliaridade para mim no desenvolvimento.


## Processo de Desenvolvimento

A utilização dessas camadas permite maior rastreabilidade do código e uma comunicação clara entre as camadas. Com isso, escolhi realizar essa comunicação entre as camadas sem a configuração da interface, por questões de reforço do conhecimento mesmo, uma vez que assim eu conseguiria visualizar na prática essa comunicação interligada entre as diferentes camadas. Além disso, escolhi a linguagem Python com o framework Flask devido a familiaridade com a linguagem e ao tempo limitado disponível para realizarmos a atividade. 

A estrutura final ficou dividida em:

- **Handler**: responsável pelas rotas HTTP.
- **Service**: responsável pelas regras de negócio e validações.
- **Repository**: responsável pela comunicação com o banco de dados.
- **Domain**: representação da entidade Figurinha.

Iniciei realizando a criação do banco de dados e a estruturação dele com os campos obrigatórios, e após isso ja estruturei a camada Domain, que é a camada que tem a definição da entidade da figurinha. Uma vez configurada, essa camada não se altera. Em seguida, fui criando e complementando os arquivos de Repository, Service e Handler por ordem de rotas, então foquei em finalizar sempre um rota ao invés de gerar o arquivo completo. 

No final a ideia era ter uma estrutura clara e modular, como exemplificado a seguir:

```text

├── figurinha.py
│
├── domain/
│   └── figurinha_domain.py
│
├── repository/
│   └── figurinha_repository.py
│
├── service/
│   └── figurinha_service.py
│
├── handlers/
│   └── figurinha_handler.py
│
├── db/
│   ├── db.py
│   ├── create_db.py
│   └── figurinhas.db
││
└── README.md
```


## Criação das Rotas

#### POST

Iniciei com a criação da rota responsável pela criação das figurinhas, que é a rota POST, e por meio dela pude validar se a comunicação e a integração entre as camadas estava funcionando como esperado. Após os devidos testes e com a rota POST funcionando com a função create, pude seguir com a criação das demais rotas mapeadas para a atividade.

#### GET

Depois garantir que os dados estavam sendo armazenados corretamente e que a comunicação entre as camadas era efetiva, implementei a primeira das rotas GET, essa para listagem das figurinhas. Essa rota foi bem simples de se desenvolver, pois a estrutura principal da atividade já estava cridada, então dentro dessa estrutura fui complementando com as funções referentes a essa rota GET para listar todas as figurinhas.

A segunda rota GET seguiu o mesmo princípio e organização, porem com as funções configuradas para realizar a busca das figurinhas pelo ID, retornando erro caso essa figurinha em específico não fosse encontrada.


#### DELETE

Para a implementação da rota DELETE foi possível reutilizar também parte da lógica criada antes para a rota GET com base no ID. 

#### PUT

A implementação da rota de UPDATE/PUT reutilizou algumas configurações anteriores também, uma vez que para realizar o update de forma efetiva, foi preciso verificar algumas questões, como: se o registro da figurinha existe e se os dados enviados para atualização são válidos.

Todas as rotas foram configuradas na seguinte ordem: 
- Configuração da função no repository
- Configuração das regras de negócios para a função da rota no service
- Configuração e chamada HTTP da rota no handler

Com base nos princípios de clean code e solid, todas as camadas se comunicando entre si, e nenhuma função com mais de uma responsabilidade.

## Pesquisas realizadas

Para conseguir fazer a atividade ponderada, solicitei ajuda do chatGPT para organizar a estrutura de pastas correta, considerando os conceitos de Clean Code aprendidos em aula. Após a criação das pastas, a abstração da atividade reduziu e foi possível realizar sem maiores dificuldades.

Utilizei como materiais de suporte o autoestudo da aula do professor Murilo, com as temáticas da construção de backend para Mobile. Utilizei também a documentação do flask e pesquisei alguns conceitos de Arquitetura na internet. Todas as pesquisas foram realizadas com o intuito de dar suporte ao aprendizado, e em nenhuma momento de gerar resultados para a atividade.
