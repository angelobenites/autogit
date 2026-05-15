# AutoGit

Una aplicación para automatizar el despliegue y subida de cambios desde local a GitHub. Es algo muy simple como colocar `autogit -m "fix: valid send email"` y listo.

## ¿Qué hace?

Asegúrate que tengas instalado Git y que ya hallas hecho el primer deploy, el script ejecuta los siguientes comados:

- `git add .`: Alista todos los archivos (excepto los que se encuentran en .gitignore)
- `git commit -m "{-m}"`: Realiza un commit con el mensaje que el usuario halla puesto el usuario
- `git push`: Sube los cambios a GitHub

## Uso

Ejecuta el comado `autgit -m "TU COMMIT"`. Explicación:

- `autogit`: El nombre de nuestra app
- `-m`: Indica que vas a pasar el commit
- `"..."`: El mensaje del commit que tengas que poner
