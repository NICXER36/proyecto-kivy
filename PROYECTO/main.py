from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex
from kivy.uix.gridlayout import GridLayout



class main(App):
    def build(self):
        return contenedor_principal()

    

    
#codigo contenedor principal
class contenedor_principal(BoxLayout):
    def __init__(self, **kwargs):
        super(contenedor_principal, self).__init__(**kwargs)
        self.orientation = 'horizontal'

        nombre = Nombre()
        sobremi = sobre_mi()
        datcontactos = datos_contacto()
        redsocial = Redes_sociales()
        
        # Agregar widgets al contenedor principal
        self.add_widget(borde())
        contenido = BoxLayout(orientation="vertical")
        contenido.add_widget(imgperfil())
        contenido.add_widget(nombre)       
        contenido.add_widget(sobremi)       
        contenido.add_widget(datcontactos) 
        contenido.add_widget(redsocial)     
        contenido.add_widget(boton_editar_perfil(nombre, sobremi, redsocial, datcontactos))
        contenido.add_widget(boton_guardar(nombre, sobremi, redsocial, datcontactos))
        self.add_widget(contenido)

        
        
    
    










#codigo imagen de perfil
class imgperfil(BoxLayout):
    def __init__(self, **kwargs):
        super(imgperfil, self).__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint = (None, None)  # tamaño fijo
        self.width = 150
        self.height = 150
        self.img = Image(source='kivy_proyecto/Scripts/PROYECTO/img/tl.png')
        self.add_widget(self.img)







#nombre
class Nombre(GridLayout):
    def __init__(self, **kwargs):
        super(Nombre, self).__init__(**kwargs)
        self.cols = 2 #columnas
        self.rows = 2 #filas
        self.txinombre = TextInput()
        self.txiapellido = TextInput()
        self.add_widget(Label(text='Nombre:'))
        self.add_widget(self.txinombre)
        self.add_widget(Label(text='Apellido:'))
        self.add_widget(self.txiapellido)



#sobre mi
class sobre_mi(BoxLayout):
    def __init__(self, **kwargs):
        super(sobre_mi, self).__init__(**kwargs)
        self.txisobre_mi = TextInput(multiline=True, size_hint_y=None, height=100)
        self.add_widget(Label(text='Sobre mí:'))
        self.add_widget(self.txisobre_mi)



#datos de contacto
class datos_contacto(GridLayout):
    def __init__(self, **kwargs):
        super(datos_contacto, self).__init__(**kwargs)
        self.cols = 2 #columnas
        self.rows = 2 #filas
        self.txiemail = TextInput()
        self.txitelefono = TextInput()
        self.add_widget(Label(text='Email:'))
        self.add_widget(self.txiemail)
        self.add_widget(Label(text='Telefono:'))
        self.add_widget(self.txitelefono)




#redes sociales
class Redes_sociales(GridLayout):
    def __init__(self, **kwargs):
        super(Redes_sociales, self).__init__(**kwargs)
        self.cols = 2 #columnas
        self.rows = 2 #filas
        self.txilinkedin = TextInput()
        self.txigithub = TextInput()
        self.add_widget(Label(text='Linkedin:'))
        self.add_widget(self.txilinkedin)
        self.add_widget(Label(text='Github:'))
        self.add_widget(self.txigithub)


#boton de descarga de CV



#boton de editar perfil
class boton_editar_perfil(Button):
        def __init__(self, nombre, sobremi, redsocial, datcontactos, **kwargs):
            super(boton_editar_perfil, self).__init__(**kwargs)
            self.text = "Editar"
            self.bind(on_press=self.activar_edicion)
            self.redsocial = redsocial
            self.datcontactos = datcontactos
            self.nombreusuario = nombre
            self.sobremi = sobremi
        def activar_edicion(self, instance):
            self.redsocial.txilinkedin.disabled = False
            self.redsocial.txigithub.disabled = False
            self.datcontactos.txiemail.disabled = False
            self.datcontactos.txitelefono.disabled = False
            self.nombreusuario.txinombre.disabled = False
            self.nombreusuario.txiapellido.disabled = False
            self.sobremi.txisobre_mi.disabled = False


#boton guardar
class boton_guardar(Button):
    def __init__(self, nombre, sobremi, redsocial, datcontactos, **kwargs):
        super(boton_guardar, self).__init__(**kwargs)
        self.text = "Guardar"
        self.bind(on_press=self.guardar_cambios)
        self.redsocial = redsocial
        self.datcontactos = datcontactos
        self.nombreusuario = nombre
        self.sobremi = sobremi

    def guardar_cambios(self, instance):
        self.redsocial.txilinkedin.disabled = True
        self.redsocial.txigithub.disabled = True
        self.datcontactos.txiemail.disabled = True
        self.datcontactos.txitelefono.disabled = True
        self.nombreusuario.txinombre.disabled = True
        self.nombreusuario.txiapellido.disabled = True
        self.sobremi.txisobre_mi.disabled = True


#borde
class borde(BoxLayout):
    def __init__(self, **kwargs):
        super(borde, self).__init__(**kwargs)
        




#inicio de la aplicacion
if __name__ == '__main__':
    main().run()  