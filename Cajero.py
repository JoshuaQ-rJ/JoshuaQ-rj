
print("bienvenido al cajero")
def operacion():
    try:
        op_hacer2= int(input("cuantas operacions desea hacer?: "))
        if op_hacer2<=0:
            print(f" el monto a depositar {op_hacer2} no es valido")
            return operacion()        
        else:        
            return op_hacer2
    except ValueError:
        print("ingrese un numero")
        return operacion()    
def retirar_dinero():
    try:
        monto_ret=int(input("cuanto desea retirar?: "))
        if monto_ret<=0:
            print(f" el monto a retirar {monto_ret} no es valido")
            return retirar_dinero()
        elif monto_ret>saldo:
            print(f" el monto a retirar {monto_ret} es mayor al saldo disponible: ")
        else:        
                return monto_ret 
    except ValueError:
         print("ingrese un numero")
         return retirar_dinero         
def depositar_dinero():
    try:
        monto_dep=int(input("cuanto desea depositar?: "))
        if monto_dep<=0:
            print(f" el monto a depositar {monto_dep} no es valido")
            return depositar_dinero()        
        else:        
            return monto_dep
    except ValueError:
         print("ingrese un numero")
         return depositar_dinero()   
def ope_hacer():
    try:
        op_hacer1=int(input("que operacion desea realizar: "))
        if 0 > op_hacer1 <4:
            print(f" el monto a depositar {op_hacer1} no es valido")
            return ope_hacer()        
        else:        
            return op_hacer1
    except ValueError:
         print("ingrese un numero")
         return ope_hacer()
    
intento=0
saldo=1000
op = operacion()
while intento!=op:
        print("--------menu--------")
        print("-1. consultar saldo-")
        print("-2.retirar dinero---")
        print("-3.depositar dinero-")
        op_hacer = ope_hacer()
        if op_hacer==1:
            print (f"su saldo disponible es: {saldo}")
            print("\n")            
            intento=intento+1
        elif op_hacer==2:
            
            retiro = retirar_dinero()
            print("\n")
            saldo -= retiro
            print(f"saldo retirado correctamente, saldo disponible {saldo}")
            print("\n")
            intento=intento+1
        elif op_hacer==3:
            
            deposito = depositar_dinero()
            saldo += deposito
            print(f"el monto fue depositado correctamente saldo disponible {saldo}")
            print("\n")
            intento=intento+1
        else:
            print("opcion invalida intente otra vez")
