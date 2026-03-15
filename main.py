from code.game import Game

game = Game()
game.run()

# import sys
# import os
#
# # Isso ajuda o Python a encontrar sua pasta 'code'
# sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#
# try:
#     from code.game import Game
#     print("Tentando iniciar o jogo...")
#     game = Game()
#     game.run()
# except Exception as e:
#     print("\n" + "="*50)
#     print("ERRO ENCONTRADO:")
#     print(e)
#     import traceback
#     traceback.print_exc()
#     print("="*50)
#     input("\nPressione ENTER para fechar e ler o erro acima...")