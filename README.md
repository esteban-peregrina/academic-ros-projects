'sudo chown -R esteban:esteban .'

Créer un package python (à faire dans le workspace):
'ros2 pkg create exo2_broadcasting --build-type ament_python --dependencies rclpy'

Rendre executable :
'chmod +x <script_name>.sh'

Commencer par copier un dossier tools/, puis lancer le setup_workspace.sh