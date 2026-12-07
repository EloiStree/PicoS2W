import time

from debug_print import DebugPrint

## This class holds an integer and the time at which it should be executed
class IndexValueIntegerToDelayValue:
    def __init__(self, integer_index, integer_value, when_to_execute):  
        self.m_index = integer_index
        self.m_integer = integer_value
        self.m_when_to_execute = when_to_execute


    
## The aim of this code is to delay integer to it execution time requested by the user in milliseconds
class IndexValueIntegerTimeMillisecondsDelayer:

    def __init__(self,p_debug_print:DebugPrint,  rtc_time_seconds=0.0, timezone_offset_seconds=0.0):
        self.delays_integer = []
        self.debug_print = p_debug_print
        self._mono_ref = time.monotonic()
        self._rtc_ref = rtc_time_seconds
        self.tz_offset = timezone_offset_seconds

    def get_current_time_on_pico_2w(self):
        return self.get_local_timestamp_in_milliseconds()

    def get_local_timestamp_in_milliseconds(self):
        """RTC time in ms, now with real millisecond precision"""
        elapsed = time.monotonic() - self._mono_ref
        secs = self._rtc_ref + elapsed + self.tz_offset
        return int(secs * 1000)


    def append_integer_to_delay_as_milliseconds(self, integer_index:int, integer_value:int, milliseconds: int) :
        if milliseconds < 0:
            return 
        current_time = self.get_local_timestamp_in_milliseconds()
        delay_value = IndexValueIntegerToDelayValue(integer_index, integer_value, current_time + milliseconds)
        self.delays_integer.insert(0, delay_value)
        self.debug_print.print(f"Appended to delayer from time: Index:{integer_index} Value:{integer_value} StartTime:{current_time} Milliseconds:{milliseconds} List Count:{len(self.delays_integer)}")


    def append_integer_to_delay_as_milliseconds_from_time(self, integer_index:int, integer_value:int, start_time: int, milliseconds: int):
        # Use get_local_timestamp_in_milliseconds() to get the current time if needed
        if milliseconds < 0:
            return 
        delay_value = IndexValueIntegerToDelayValue(integer_index, integer_value, start_time + milliseconds)
        self.delays_integer.insert(0, delay_value)
        self.debug_print.print(f"Appended to delayer from time: Index:{integer_index} Value:{integer_value} StartTime:{start_time} Milliseconds:{milliseconds} List Count:{len(self.delays_integer)}")

    def check_for_integer_to_execute(self) -> list[IndexValueIntegerToDelayValue]:
        if not self.delays_integer:
            return []

        current_time = self.get_local_timestamp_in_milliseconds()
        ready = []

        array_length = len(self.delays_integer)
        for i in range(array_length - 1, -1, -1):
            delay_value = self.delays_integer[i]
            if delay_value.m_when_to_execute <= current_time:
                ready.append(delay_value)
                self.delays_integer.pop(i)
                self.debug_print.print(f"Executed integer: Index:{delay_value.m_index} Value:{delay_value.m_integer} ScheduledTime:{delay_value.m_when_to_execute} CurrentTime:{current_time}")
        return ready
