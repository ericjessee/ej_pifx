import jack

def init_client():
    client = jack.Client('midi_control')
    client.midi_inports.register("midi_input")
    client.activate()
    return client

def deinit_client():
    client.deactivate()
    client.close()

