# import unittest
import sys
import FreeSimpleGUI as sg


# class MyTestCases(unittest.TestCase):
#     pass

def test_echo_stdout_stderr_both_rerouted():
    layout = [
        [sg.Multiline(size=(40, 5), reroute_stdout=True, reroute_stderr=True, echo_stdout_stderr=True, key='ML')]
    ]
    window = sg.Window('Test1', layout, finalize=True, auto_close=True, auto_close_duration=3)
    print('This is a stdout message.')
    print('This is a stderr message.', file=sys.stderr)
    event, values = window.read()


def test_echo_stdout_rerouted():
    layout = [
        [sg.Multiline(size=(40, 5), reroute_stdout=True, reroute_stderr=False, echo_stdout_stderr=True, key='ML')]
    ]
    window = sg.Window('Test2', layout, finalize=True, auto_close=True, auto_close_duration=3)
    print('This is a stdout message.')
    print('This is a stderr message. Not printed in UI', file=sys.stderr)
    event, values = window.read()


def test_echo_stderr_rerouted():
    layout = [
        [sg.Multiline(size=(40, 5), reroute_stdout=False, reroute_stderr=True, echo_stdout_stderr=True, key='ML')]
    ]
    window = sg.Window('Test3', layout, finalize=True, auto_close=True, auto_close_duration=3)
    print('This is a stdout message. Not printed in UI')
    print('This is a stderr message.', file=sys.stderr)
    event, values = window.read()


def test_echo_no_reroute():
    layout = [
        [sg.Multiline(size=(40, 5), reroute_stdout=True, reroute_stderr=True, echo_stdout_stderr=False, key='ML')]
    ]
    window = sg.Window('Test4', layout, finalize=True, auto_close=True, auto_close_duration=3)
    print('This is a stdout message. Only printed in UI')
    print('This is a stderr message. Only printed in UI', file=sys.stderr)
    event, values = window.read()


if __name__ == '__main__':
    # unittest.main()
    test_echo_stdout_stderr_both_rerouted()
    test_echo_stdout_rerouted()
    test_echo_stderr_rerouted()
    test_echo_no_reroute()
