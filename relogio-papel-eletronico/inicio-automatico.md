# Início automático e acerto da hora

O serviço abaixo inicia o relógio junto com o Raspberry Pi. Troque `SEU_USUARIO` pelo seu usuário.

1. Instale o acerto de hora: `sudo apt install -y ntpdate`
2. Crie o arquivo do serviço: `sudo nano /etc/systemd/system/relogio.service`
3. Cole este conteúdo:

```ini
[Unit]
Description=Relogio em papel eletronico
After=network.target

[Service]
ExecStart=/usr/bin/python3 -u /home/SEU_USUARIO/relogio/relogio.py
WorkingDirectory=/home/SEU_USUARIO/relogio
Restart=always
User=SEU_USUARIO

[Install]
WantedBy=multi-user.target
```

4. Ative e inicie: `sudo systemctl enable --now relogio.service`
5. Confira: `sudo systemctl status relogio.service`
6. Veja as mensagens: `sudo journalctl -f -u relogio.service`
