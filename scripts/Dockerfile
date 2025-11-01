FROM odoo:17

USER root

RUN mkdir -p /etc/odoo/{etc,addons,custom_addons}

RUN pip3 install pynacl


COPY ./etc/odoo.conf /etc/odoo/odoo.conf
COPY ./addons /etc/odoo/addons
COPY ./custom_addons /etc/odoo/custom_addons


EXPOSE 8069

ENTRYPOINT ["odoo", "-c", "/etc/odoo/odoo.conf"]
