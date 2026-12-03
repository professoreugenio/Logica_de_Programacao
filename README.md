# Logica_de_Programacao
Conteúdo do curso de Lógica de Programação no IJCPM-Riomar-Kennedy

# COMANDOS INICIAIS DO GIT

## CLONAR
git clone
<!-- Para colar o caminho do repositório
utilize [SHIFT] + [INSERT] -->

## PRIMEIRA CONEXÃO DO USUÁRIO DO RESPOSITÓRIO
<!-- No terminal digite o 1º comando e tecle ENTER -->
git config --global user.email "seuemail"
git config --global user.name "seunomedeusuario"

<!-- É importante estar conectado no github para
o sistema permitir atualização. -->

## ROTINA PARA ATUALIZAR O REPOSITÓRIO (ENVIO)
git add .
git commit -m "nome da atualização"
git push

## ROTINA PARA ATUALIZAR LOCAL (DOWNLOAD)
git pull origin main

O main é a branch principal do repositório

## USO DE BRANCH
git branch
<!-- listar as branch(ramos da árvore principal)  -->

git switch -c nomenovabranch
<!-- criar um nova branch -->

git switch nomedabranch
<!-- para mudar de branch -->

git push -u origin nomedabranch
<!-- sempre na primeira vez, depois
só use o git push  -->