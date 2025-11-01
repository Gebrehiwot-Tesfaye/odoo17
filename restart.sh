clear
docker-compose down && docker-compose up -d --build
sleep 2
docker exec -it starpay_comunity tail -f /etc/odoo/odoo-server.log