from rich import print


def validar_cadastro(Nome):
  return len(Nome)>= 2 



class   Produto:
    def __init__(self, nome, preco, quantidade=0):
        self.nome = nome
        self.preco = preco
        self.quantidade=quantidade

    def valor_total(self):
        print(f' o valor total é {self.preco+self.quantidade}')

class Estoque:
    def __init__(self):
        self.lista_produto=[]

    def cadastrar_produto(self, produto):
        if produto not in self.lista_produto:
            self.lista_produto.append(produto)
            
        else:
            print('Esse produto já está cadastrado!')

    def listar_estoque(self):
        if not self.lista_produto:
            print('Voce ainda não adicionou nenhum produto no estoque.')
            return
        for i, produto in enumerate(self.lista_produto,1):
             print(f'[yellow]PRODUTO {i}: {produto.nome}[/]'
                  f'\n[blue]QUANTIDADE:{produto.quantidade}[/]'
                  f'\n[green]Preço:{produto.preco}[/]')
             print('-'*30)


    def vender_produto(self,venda,qnts):
        for produto in self.lista_produto:
          if produto.nome == venda:
              if produto.quantidade > 0:
                produto.quantidade-= qnts
                print(f'[green]Venda confirmada do produto {venda}, sendo a quantidade {qnts} calculando o valor de: R$ {produto.preco*qnts} ')
                return
             
          else:
              print('O produto já foi vendido')
    
    def repor_estoque(self,repor,qnts2):
        for produto in self.lista_produto:
            if produto.nome == repor:
                produto.quantidade+=qnts2
            else:
                print('Esse produto não existe')

    def buscar_produto(self, nome):
        for produto in self.lista_produto:
            if produto.nome== nome:
                print('O Produto em questão:'
                f'\n[yellow]PRODUTO: {produto.nome}[/]'
                  f'\n[blue]QUANTIDADE:{produto.quantidade}[/]'
                  f'\n[green]Preço:{produto.preco}[/]')
    
    def valor_total(self):
        total=0
        for produto in self.lista_produto:
            if produto in self.lista_produto:
             total += produto.preco*produto.quantidade
             print (f'O valor total no seu estoque é: {total} ')
            else:
                print('Infelizmente não existe produtos no seu estoque.' \
                'Retorne outra hora.')


def main():
   apresentar=input('Qual será o nome do estoque em questão:')
   minha_lista=Estoque()

   while True:
        print('1-Cadastrar Produto')
        print('2-Listar produto')
        print('3-Vender Produto')
        print('4-repor estoque')
        print('5-Buscar produto')
        print('6-Ver valor total do estoque')
        print('7-Sair')

        opc= int(input())

        if opc== 1:
            while True:
                nome=input('Digite o nome do produto:')
                quantidade=int(input('Digite a quantidade:'))
                preco=int(input('Digite o preço do produto: R$'))
                if validar_cadastro(nome):
                    produto=Produto(nome,preco,quantidade)
                    minha_lista.cadastrar_produto(produto)
                    break
                else:
                    print(f'[red]Esse Produto é desconhecido[/]')
        elif opc== 2:
           minha_lista.listar_estoque()
         
        elif opc==3:
         pergunta=input('Digite o produto que voce deseja vender:')
         pergunta2=int(input('Digite o quantidade que voce deseja vender:'))
         minha_lista.vender_produto(pergunta,pergunta2)

        elif opc==4:
         repor1=input('Digite o produto que voce deseja repor:')
         repor2=int(input('Digite a quantidade que voce deseja repor:'))
         minha_lista.repor_estoque(repor1,repor2)
        
        elif opc==5:
         buscar=input('Digite o nome do produto:')
         minha_lista.buscar_produto(buscar)

        elif opc==6:
            minha_lista.valor_total()
          
            

if __name__=="__main__":
    main()
