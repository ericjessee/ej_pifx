import jack

def init_client():
    client = jack.Client('midi_control')
    port = client.midi_inports.register("midi_input")
    client.activate()
    return client, port

def deinit_client():
    client.deactivate()
    client.close()
