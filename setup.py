from cx_Freeze import setup, Executable

config=Executable(
    script='main.py',
    icon='icon.ico',
    base='gui'
)
setup(
    options={'build_exe':{
        'include_msvcr':True,
    }}, 
    executables=[config]
)