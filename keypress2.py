# from pynput.keyboard import Key, Listener

# def show(key):
  
#     print('\nYou Entered {0}'.format( key))
  
#     if key == Key.delete:

        
#         return False
  
# # Collect all event until released
# with Listener(on_press = show) as listener:   
#     listener.join()


from pynput import keyboard
while True:
# The event listener will be running in this block
    with keyboard.Events() as events:
    # Block at most one second
        event = events.get(5.0)
    if event is None:
        print('You did not press a key within 5 second')
        print("Please focus on your work!")
    else:
        print('Received event {}'.format(event))


