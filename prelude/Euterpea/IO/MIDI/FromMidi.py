#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaef1ab4a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Euterpea/IO/MIDI/FromMidi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.MIDI.FromMidi (the Euterpea package, with FromMidi2): music
from MIDI files.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.num import Rational  #9 (line in Coconut source)
from prelude.Codec.Midi import Message  #10 (line in Coconut source)
from prelude.Codec.Midi import Midi  #10 (line in Coconut source)
from prelude.Codec.Midi import MultiTrack  #10 (line in Coconut source)
from prelude.Codec.Midi import NoteOff  #10 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #10 (line in Coconut source)
from prelude.Codec.Midi import ProgramChange  #10 (line in Coconut source)
from prelude.Codec.Midi import TempoChange  #10 (line in Coconut source)
from prelude.Codec.Midi import Ticks  #10 (line in Coconut source)
from prelude.Codec.Midi import TicksPerBeat  #10 (line in Coconut source)
from prelude.Codec.Midi import TimeDiv  #10 (line in Coconut source)
from prelude.Codec.Midi import Track  #10 (line in Coconut source)
from prelude.Codec.Midi import toAbsTime  #10 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.GeneralMidi import fromGM  #24 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import MEvent  #25 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import Performance  #25 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.MEvent import perform  #25 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.ToMidi import _PERCUSSION  #26 (line in Coconut source)
from prelude.Euterpea.IO.MIDI.ToMidi import splitByInst  #26 (line in Coconut source)
from prelude.Euterpea.Music import AbsPitch  #27 (line in Coconut source)
from prelude.Euterpea.Music import Dur  #27 (line in Coconut source)
from prelude.Euterpea.Music import InstrumentName  #27 (line in Coconut source)
from prelude.Euterpea.Music import Music  #27 (line in Coconut source)
from prelude.Euterpea.Music import Music1  #27 (line in Coconut source)
from prelude.Euterpea.Music import OfVolume  #27 (line in Coconut source)
from prelude.Euterpea.Music import Percussion  #27 (line in Coconut source)
from prelude.Euterpea.Music import Pitch  #27 (line in Coconut source)
from prelude.Euterpea.Music import Volume  #27 (line in Coconut source)
from prelude.Euterpea.Music import chord  #27 (line in Coconut source)
from prelude.Euterpea.Music import instrument  #27 (line in Coconut source)
from prelude.Euterpea.Music import line  #27 (line in Coconut source)
from prelude.Euterpea.Music import note  #27 (line in Coconut source)
from prelude.Euterpea.Music import offset  #27 (line in Coconut source)
from prelude.Euterpea.Music import pitch  #27 (line in Coconut source)
from prelude.Euterpea.Music import removeZeros  #27 (line in Coconut source)
from prelude.Euterpea.Music import rest  #27 (line in Coconut source)
from prelude.Euterpea.Music import tempo  #27 (line in Coconut source)


class _Played(_coconut.NamedTuple("_Played", [("start", 'Dur'), ("d", 'Dur'), ("key", 'AbsPitch'), ("volume", 'Volume')])):  #49 (line in Coconut source)
    """A note of a track, with times in whole notes."""  #50 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('start', 'd', 'key', 'volume')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        start: Dur  #49 (line in Coconut source)
        d: Dur  #49 (line in Coconut source)
        key: AbsPitch  #49 (line in Coconut source)
        volume: Volume  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, d, key, volume,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'd', 'key', 'volume'))  #49 (line in Coconut source)

class _NewTempo(_coconut.NamedTuple("_NewTempo", [("start", 'Dur'), ("tempo", 'int')])):  #53 (line in Coconut source)
    """Where the microseconds per beat change."""  #54 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('start', 'tempo')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        start: Dur  #53 (line in Coconut source)
        tempo: int  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, tempo,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'tempo'))  #53 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def _whole_notes(division: TimeDiv, ticks: Ticks) -> Rational:  #57 (line in Coconut source)
        """How many whole notes some ticks are."""  #57 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TicksPerBeat, 'TicksPerBeat', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        if _coconut.isinstance(division, TicksPerBeat):  #60 (line in Coconut source)
            per_beat = _coconut.data_fields_tuple(_coconut.fields_of(TicksPerBeat)(division))[0]  #60 (line in Coconut source)
            return Rational(ticks, per_beat * 4)  #60 (line in Coconut source)
        return Rational(ticks, division.frames * division.ticks)  # type: ignore  #61 (line in Coconut source)


else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 division, ticks', {"division": 'TimeDiv', "ticks": 'Ticks', "return": 'Rational'})  #57 (line in Coconut source)
    def _whole_notes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """How many whole notes some ticks are."""  #57 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ticks" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ticks")  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TicksPerBeat if TYPE_CHECKING or _coconut_type(TicksPerBeat) is _coconut_type else _coconut_checkable(TicksPerBeat)):  #60 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, TicksPerBeat, 'TicksPerBeat', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    _coconut_match_set_name_ticks = _coconut_match_temp_1  #60 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_per_beat = _coconut_match_temp_2[0]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #60 (line in Coconut source)
                        _coconut_match_check_0 = None  #60 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, TicksPerBeat, 'TicksPerBeat', 1, ())  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                per_beat = _coconut_match_set_name_per_beat  #60 (line in Coconut source)
                ticks = _coconut_match_set_name_ticks  #60 (line in Coconut source)

                return _coconut_tail_call_of(Rational)(ticks, per_beat * 4)  #60 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #61 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("division" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ticks" in _coconut_match_kwargs)):  # type: ignore  #61 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("division")  # type: ignore  #61 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ticks")  # type: ignore  #61 (line in Coconut source)
                _coconut_match_set_name_division = _coconut_match_temp_3  # type: ignore  #61 (line in Coconut source)
                _coconut_match_set_name_ticks = _coconut_match_temp_4  # type: ignore  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #61 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #61 (line in Coconut source)
                division = _coconut_match_set_name_division  # type: ignore  #61 (line in Coconut source)
                ticks = _coconut_match_set_name_ticks  # type: ignore  #61 (line in Coconut source)

                return _coconut_tail_call_of(Rational)(ticks, division.frames * division.ticks)  # type: ignore  #61 (line in Coconut source)



        if not _coconut_match_check_0:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _whole_notes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #57 (line in Coconut source)




def _is_off(message: Message) -> bool:  #64 (line in Coconut source)
    """Whether a message ends a note (one that starts it silently does too)."""  #65 (line in Coconut source)
    return (isinstance)(message, NoteOff) or (  #66 (line in Coconut source)
        (isinstance)(message, NoteOn) and message.velocity == 0)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_off)  #64 (line in Coconut source)


def _ends(track: Track[Ticks]) -> T.Dict[(_coconut.typing.Tuple[int, AbsPitch]), T.List[(_coconut.typing.Tuple[Ticks, int])]]:  #71 (line in Coconut source)
    """When each channel's notes of each pitch end, and which message that is."""  #72 (line in Coconut source)
    return collectby(_coconut.operator.itemgetter((0)), [((m.channel, m.key), (when, i)) for i, (when, m) in enumerate(track) if _is_off(m)], _coconut.operator.itemgetter((1)))  # type: ignore  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends)  #71 (line in Coconut source)


def _programs(track: Track[Ticks]) -> _coconut.typing.Iterable[frozendict[int, int]]:  #80 (line in Coconut source)
    """What instrument each channel has before each message."""  #81 (line in Coconut source)
    return scan(  #82 (line in Coconut source)
        lambda known, timed: (  #83 (line in Coconut source)
            known | frozendict({timed[1].channel: timed[1].preset})  #84 (line in Coconut source)
            if (isinstance)(timed[1], ProgramChange)  #85 (line in Coconut source)
            else known),  #86 (line in Coconut source)
        track,  #88 (line in Coconut source)
        frozendict())  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_programs)  #80 (line in Coconut source)


def _notes(division: TimeDiv, track: Track[Ticks]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[InstrumentName, _Played])]:  #93 (line in Coconut source)
    """A track's notes, by when they start. One that nothing ends lasts as long as the track."""  #94 (line in Coconut source)
    ends = _ends(track)  #95 (line in Coconut source)
    last = max((_coconut_obj[0] for _coconut_obj in track), default=0)  #96 (line in Coconut source)

    def played(  #98 (line in Coconut source)
        i: int,  #99 (line in Coconut source)
        when: Ticks,  #100 (line in Coconut source)
        m: NoteOn,  #101 (line in Coconut source)
        programs: frozendict[int, int]) -> (  #102 (line in Coconut source)
        _coconut.typing.Tuple[InstrumentName, _Played]):  #103 (line in Coconut source)
        end = next(iter((at for at, j in ends.get((m.channel, m.key), []) if j > i)), last)  #104 (line in Coconut source)
        name = (  #105 (line in Coconut source)
            Percussion  #106 (line in Coconut source)
            if m.channel == _PERCUSSION  #107 (line in Coconut source)
            else fromGM(programs.get(m.channel, 0)))  #108 (line in Coconut source)
        start = _whole_notes(division, when)  #110 (line in Coconut source)
        return (  #111 (line in Coconut source)
            name, _Played(start, _whole_notes(division, end) - start, m.key, m.velocity))  #112 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(played, None,  #98 (line in Coconut source)
        lambda: {"int": lambda: int,  #99 (line in Coconut source)
        "Ticks": lambda: Ticks,  #100 (line in Coconut source)
        "NoteOn": lambda: NoteOn,  #101 (line in Coconut source)
        "frozendict": lambda: frozendict,  #102 (line in Coconut source)
        "_coconut": lambda: _coconut, "InstrumentName": lambda: InstrumentName, "_Played": lambda: _Played})  #103 (line in Coconut source)


    return [  #115 (line in Coconut source)
        played(i, when, m, programs)  #116 (line in Coconut source)
        for i, ((when, m), programs) in enumerate(zip(track, _programs(track)))  #117 (line in Coconut source)
        if (isinstance)(m, NoteOn) and m.velocity > 0]  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_notes)  #93 (line in Coconut source)


def _tempos(division: TimeDiv, tracks: _coconut.typing.Sequence[Track[Ticks]]) -> _coconut.typing.Sequence[_NewTempo]:  #122 (line in Coconut source)
    return sorted([  #123 (line in Coconut source)
            _NewTempo(_whole_notes(division, when), m.tempo)  #125 (line in Coconut source)
            for track in tracks  #126 (line in Coconut source)
            for when, m in track  #127 (line in Coconut source)
            if (isinstance)(m, TempoChange)],  #128 (line in Coconut source)
        key=((lambda _coconut_obj: _coconut_obj.start) if TYPE_CHECKING else _coconut.operator.attrgetter("start")))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tempos)  #122 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def _offset(d: Dur, music: Music[_coconut_typevar_A_0]) -> Music[_coconut_typevar_A_0]:  #134 (line in Coconut source)
    if d:  #134 (line in Coconut source)
        return _coconut_tail_call_of(offset)(d, music)  #134 (line in Coconut source)
    return music  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_offset)  #134 (line in Coconut source)


def _to_music(notes: _coconut.typing.Sequence[_Played], tempos: _coconut.typing.Sequence[_NewTempo]) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #137 (line in Coconut source)
    """Notes, with what's after each change of tempo inside of it."""  #138 (line in Coconut source)
    changes = [  #139 (line in Coconut source)
        _NewTempo(0, 500000),  #140 (line in Coconut source)
        *(new for new in tempos if new.start <= max((_coconut_obj.start for _coconut_obj in notes), default=0))]  #141 (line in Coconut source)
    ends = [*map(((lambda _coconut_obj: _coconut_obj.start) if TYPE_CHECKING else _coconut.operator.attrgetter("start")), changes[1:]), _math.inf]  #143 (line in Coconut source)

    @_coconut_tco  #145 (line in Coconut source)
    def within(after: Music[T.Any], where: (_coconut.typing.Tuple[_NewTempo, _NewTempo, Dur])) -> Music[T.Any]:  #145 (line in Coconut source)
        before, new, end = where  #146 (line in Coconut source)
        here = [  #147 (line in Coconut source)
            _offset(  #148 (line in Coconut source)
                played.start - new.start,  #149 (line in Coconut source)
                note(played.d, (pitch(played.key), played.volume)))  #150 (line in Coconut source)
            for played in notes if new.start <= played.start < end]  #152 (line in Coconut source)
        inside = chord(  #154 (line in Coconut source)
            [*here, *([] if end == _math.inf else [_offset(end - new.start, after),])])  #155 (line in Coconut source)
        if before.tempo != new.tempo:  #159 (line in Coconut source)
            return _coconut_tail_call_of(tempo)(Rational(before.tempo, new.tempo), inside)  #158 (line in Coconut source)
        return inside  #159 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(within, None, lambda: {"Music": lambda: Music, "T": lambda: T, "_coconut": lambda: _coconut, "_NewTempo": lambda: _NewTempo, "Dur": lambda: Dur})  #145 (line in Coconut source)


    return reduce(  #163 (line in Coconut source)
        within, reversed([*zip([changes[0], *changes], changes, ends),]), rest(0))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_music)  #137 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def fromMidi(midi: Midi) -> Music1:  #168 (line in Coconut source)
    """
    fromMidi :: Midi -> Music1
    -- with each track's notes of each instrument at once. (In a file with
    --  more than one track, all of them follow the tempos that any has)
    """  #173 (line in Coconut source)
    tracks = list(map(toAbsTime, midi.tracks))  #174 (line in Coconut source)
    division = midi.timeDiv  #175 (line in Coconut source)
    together = (isinstance)(midi.fileType, MultiTrack)  #176 (line in Coconut source)

    def of_track(track: Track[Ticks]) -> _coconut.typing.Sequence[Music[T.Any]]:  #178 (line in Coconut source)
        tempos = _tempos(division, tracks if together else [track,])  #179 (line in Coconut source)
        by_instrument = collectby(_coconut.operator.itemgetter((0)), _notes(division, track), _coconut.operator.itemgetter((1)))  #180 (line in Coconut source)
        return [  #181 (line in Coconut source)
            instrument(name, _to_music(notes, tempos))  #182 (line in Coconut source)
            for name, notes in by_instrument.items()]  #183 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_track, None, lambda: {"Track": lambda: Track, "Ticks": lambda: Ticks, "_coconut": lambda: _coconut, "Music": lambda: Music, "T": lambda: T})  #178 (line in Coconut source)


    found = [music for track in tracks for music in of_track(track)]  #186 (line in Coconut source)
    if TYPE_CHECKING:  #187 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((p, (OfVolume(v),))) for [p, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #187 (line in Coconut source)
    else:  #187 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #187 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #187 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #187 (line in Coconut source)
                p = _coconut_sentinel  #187 (line in Coconut source)
                v = _coconut_sentinel  #187 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #187 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, v))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #187 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #187 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, v))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_5[0]  #187 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_5[1]  #187 (line in Coconut source)
            if _coconut_match_kwargs:  #187 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, v))', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)
            p = _coconut_match_set_name_p  #187 (line in Coconut source)
            v = _coconut_match_set_name_v  #187 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #187 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)
            return (p, (OfVolume(v),))  #187 (line in Coconut source)

    return _coconut_tail_call_of(chord(found).__fmap__)((((lambda _coconut_lambda_arg_0: ([((p, (OfVolume(v),))) for [p, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #187 (line in Coconut source)


# Finding melodies and chords:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMidi)  #168 (line in Coconut source)


class _coconut_union_Chunk(_coconut.union_base):  #193 (line in Coconut source)
    """
    data Chunk = Par [Chunk] | Seq [Chunk] | Chord [Chunk] | E MEvent | R Onset Dur
    -- notes, put together by when they are
    """  #197 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChunkPar], _coconut.typing.Type[ChunkSeq], _coconut.typing.Type[ChunkChord], _coconut.typing.Type[ChunkEvent], _coconut.typing.Type[ChunkRest]], ...]]'  #193 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Chunk]]'  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        _coconut_union_variants = ('ChunkPar', 'ChunkSeq', 'ChunkChord', 'ChunkEvent', 'ChunkRest')  #193 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Chunk = _coconut.class_named(_coconut_py_str('Chunk'))(_coconut_union_Chunk)  #193 (line in Coconut source)
class ChunkPar(_coconut_union_Chunk, _coconut.NamedTuple("ChunkPar", [("chunks", '_coconut.typing.Sequence[Chunk]')]), _coconut.union_variant):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('chunks',)  #198 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        chunks: _coconut.typing.Sequence[Chunk]  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #198 (line in Coconut source)
class ChunkSeq(_coconut_union_Chunk, _coconut.NamedTuple("ChunkSeq", [("chunks", '_coconut.typing.Sequence[Chunk]')]), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ('chunks',)  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        chunks: _coconut.typing.Sequence[Chunk]  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #199 (line in Coconut source)
class ChunkChord(_coconut_union_Chunk, _coconut.NamedTuple("ChunkChord", [("chunks", '_coconut.typing.Sequence[Chunk]')]), _coconut.union_variant):  #200 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('chunks',)  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        chunks: _coconut.typing.Sequence[Chunk]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chunks,) = _coconut.data_field_getters(1)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chunks',))  #200 (line in Coconut source)
class ChunkEvent(_coconut_union_Chunk, _coconut.NamedTuple("ChunkEvent", [("event", 'MEvent')]), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('event',)  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        event: MEvent  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (event,) = _coconut.data_field_getters(1)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('event',))  #201 (line in Coconut source)
class ChunkRest(_coconut_union_Chunk, _coconut.NamedTuple("ChunkRest", [("onset", 'Dur'), ("d", 'Dur')]), _coconut.union_variant):  #202 (line in Coconut source)
    __slots__ = ()  #202 (line in Coconut source)
    _coconut_is_data = True  #202 (line in Coconut source)
    __match_args__ = ('onset', 'd')  #202 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #202 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #202 (line in Coconut source)
    def __eq__(self, other):  #202 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #202 (line in Coconut source)
    def __hash__(self):  #202 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #202 (line in Coconut source)
    if not TYPE_CHECKING:  #202 (line in Coconut source)
        onset: Dur  #202 (line in Coconut source)
        d: Dur  #202 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #202 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #202 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #202 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #202 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #202 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (onset, d,) = _coconut.data_field_getters(2)  #202 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #202 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('onset', 'd'))  #202 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    Chunk: _coconut.typing.TypeAlias = ChunkPar | ChunkSeq | ChunkChord | ChunkEvent | ChunkRest  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    _coconut_union_Chunk.__union_variants__ = (ChunkPar, ChunkSeq, ChunkChord, ChunkEvent, ChunkRest)  #193 (line in Coconut source)
    _coconut_union_Chunk.__union__ = _coconut_union_Chunk  #193 (line in Coconut source)
    Chunk = _coconut_union_Chunk  #193 (line in Coconut source)

if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def chunkOnset(chunk: Chunk) -> Dur:  #205 (line in Coconut source)
        """
    chunkOnset :: Chunk -> Onset
    """  #205 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #205 (line in Coconut source)
            if _coconut.isinstance(chunk, ChunkPar) or _coconut.isinstance(chunk, ChunkSeq) or _coconut.isinstance(chunk, ChunkChord) or _coconut.isinstance(chunk, ChunkEvent) or _coconut.isinstance(chunk, ChunkRest):  #205 (line in Coconut source)
                pass  #205 (line in Coconut source)
            else:  #205 (line in Coconut source)
                _coconut.match_must_be_total(chunk)  #205 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkPar):  #210 (line in Coconut source)
            _coconut_case_chunks_0 = chunk.chunks  #210 (line in Coconut source)
            return min(map(chunkOnset, _coconut_case_chunks_0), default=0)  #210 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkSeq):  #211 (line in Coconut source)
            _coconut_case_chunks_1 = chunk.chunks  #211 (line in Coconut source)
            return chunkOnset(_coconut_case_chunks_1[0])  #211 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkChord):  #212 (line in Coconut source)
            _coconut_case_chunks_2 = chunk.chunks  #212 (line in Coconut source)
            return chunkOnset(_coconut_case_chunks_2[0])  #212 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkEvent):  #213 (line in Coconut source)
            event = chunk.event  #213 (line in Coconut source)
            return event.eTime  #213 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkRest):  #214 (line in Coconut source)
            onset = chunk.onset  #214 (line in Coconut source)
            return onset  #214 (line in Coconut source)


        raise _coconut.NotImplementedError  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('1 chunk', {"chunk": 'Chunk', "return": 'Dur'})  #205 (line in Coconut source)
    def chunkOnset(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """
    chunkOnset :: Chunk -> Onset
    """  #205 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #205 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #205 (line in Coconut source)
        while True:  #205 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #205 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
            if not _coconut_match_check_1:  #210 (line in Coconut source)
                if _coconut_match_args_len == 1:  #210 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #210 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ChunkPar):  #210 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ChunkPar and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, ChunkPar, 'ChunkPar', 1)  #210 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #210 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_7[0]  #210 (line in Coconut source)
                            if not _coconut_match_kwargs:  #210 (line in Coconut source)
                                _coconut_match_check_1 = True  #210 (line in Coconut source)
                if _coconut_match_check_1:  #210 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #210 (line in Coconut source)

                    return min(map(chunkOnset, chunks), default=0)  #210 (line in Coconut source)

            if not _coconut_match_check_1:  #211 (line in Coconut source)
                if _coconut_match_args_len == 1:  #211 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #211 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, ChunkSeq):  #211 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is ChunkSeq and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, ChunkSeq, 'ChunkSeq', 1)  #211 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #211 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_9[0]  #211 (line in Coconut source)
                            if not _coconut_match_kwargs:  #211 (line in Coconut source)
                                _coconut_match_check_1 = True  #211 (line in Coconut source)
                if _coconut_match_check_1:  #211 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #211 (line in Coconut source)

                    try:  #211 (line in Coconut source)
                        _coconut_tre_check_0 = chunkOnset is _coconut_recursive_func_0  #211 (line in Coconut source)
                    except _coconut.NameError:  #211 (line in Coconut source)
                        _coconut_tre_check_0 = False  #211 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #211 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(chunks[0])  #211 (line in Coconut source)
                        continue  #211 (line in Coconut source)
                    else:  #211 (line in Coconut source)
                        return _coconut_tail_call_of(chunkOnset)(chunks[0])  #211 (line in Coconut source)


            if not _coconut_match_check_1:  #212 (line in Coconut source)
                if _coconut_match_args_len == 1:  #212 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #212 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, ChunkChord):  #212 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ChunkChord and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, ChunkChord, 'ChunkChord', 1)  #212 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #212 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_11[0]  #212 (line in Coconut source)
                            if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                _coconut_match_check_1 = True  #212 (line in Coconut source)
                if _coconut_match_check_1:  #212 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #212 (line in Coconut source)

                    try:  #212 (line in Coconut source)
                        _coconut_tre_check_0 = chunkOnset is _coconut_recursive_func_0  #212 (line in Coconut source)
                    except _coconut.NameError:  #212 (line in Coconut source)
                        _coconut_tre_check_0 = False  #212 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #212 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(chunks[0])  #212 (line in Coconut source)
                        continue  #212 (line in Coconut source)
                    else:  #212 (line in Coconut source)
                        return _coconut_tail_call_of(chunkOnset)(chunks[0])  #212 (line in Coconut source)


            if not _coconut_match_check_1:  #213 (line in Coconut source)
                if _coconut_match_args_len == 1:  #213 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #213 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, ChunkEvent):  #213 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ChunkEvent and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, ChunkEvent, 'ChunkEvent', 1)  #213 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #213 (line in Coconut source)
                            _coconut_match_set_name_event = _coconut_match_temp_13[0]  #213 (line in Coconut source)
                            if not _coconut_match_kwargs:  #213 (line in Coconut source)
                                _coconut_match_check_1 = True  #213 (line in Coconut source)
                if _coconut_match_check_1:  #213 (line in Coconut source)
                    event = _coconut_match_set_name_event  #213 (line in Coconut source)

                    return event.eTime  #213 (line in Coconut source)

            if not _coconut_match_check_1:  #214 (line in Coconut source)
                if _coconut_match_args_len == 1:  #214 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #214 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, ChunkRest):  #214 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ChunkRest and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, ChunkRest, 'ChunkRest', 2)  #214 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #214 (line in Coconut source)
                            _coconut_match_set_name_onset = _coconut_match_temp_15[0]  #214 (line in Coconut source)
                            if not _coconut_match_kwargs:  #214 (line in Coconut source)
                                _coconut_match_check_1 = True  #214 (line in Coconut source)
                if _coconut_match_check_1:  #214 (line in Coconut source)
                    onset = _coconut_match_set_name_onset  #214 (line in Coconut source)

                    return onset  #214 (line in Coconut source)



            if _coconut_match_check_1 is False:  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def chunkOnset', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
            return None  #205 (line in Coconut source)

    _coconut_recursive_func_0 = chunkOnset  #205 (line in Coconut source)



def chunkEnd(chunk: Chunk) -> Dur:  #217 (line in Coconut source)
    """
    chunkEnd :: Chunk -> Onset
    """  #220 (line in Coconut source)
    return chunkOnset(chunk) + chunkDur(chunk)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunkEnd)  #217 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def chunkDur(chunk: Chunk) -> Dur:  #224 (line in Coconut source)
        """
    chunkDur :: Chunk -> Dur
    """  #224 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #224 (line in Coconut source)
            if _coconut.isinstance(chunk, ChunkPar) or _coconut.isinstance(chunk, ChunkSeq) or _coconut.isinstance(chunk, ChunkChord) or _coconut.isinstance(chunk, ChunkEvent) or _coconut.isinstance(chunk, ChunkRest):  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(chunk)  #224 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkPar):  #229 (line in Coconut source)
            _coconut_case_chunks_3 = chunk.chunks  #229 (line in Coconut source)
            _coconut_case_chunk_0 = chunk  #229 (line in Coconut source)
            return max(map(chunkEnd, _coconut_case_chunks_3), default=0) - chunkOnset(_coconut_case_chunk_0)  #229 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkSeq):  #232 (line in Coconut source)
            _coconut_case_chunks_4 = chunk.chunks  #232 (line in Coconut source)
            return sum(map(chunkDur, _coconut_case_chunks_4))  #232 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkChord):  #233 (line in Coconut source)
            _coconut_case_chunks_5 = chunk.chunks  #233 (line in Coconut source)
            return chunkDur(_coconut_case_chunks_5[0])  #233 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkEvent):  #234 (line in Coconut source)
            event = chunk.event  #234 (line in Coconut source)
            return event.eDur  #234 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkRest):  #235 (line in Coconut source)
            d = chunk.d  #235 (line in Coconut source)
            return d  #235 (line in Coconut source)


        raise _coconut.NotImplementedError  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    @_coconut_match_params('0 chunk', {"chunk": 'Chunk', "return": 'Dur'})  #224 (line in Coconut source)
    def chunkDur(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)
        """
    chunkDur :: Chunk -> Dur
    """  #224 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #224 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #224 (line in Coconut source)
        while True:  #224 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #224 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
            if not _coconut_match_check_2:  #229 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("chunk" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("chunk")  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, ChunkPar):  #229 (line in Coconut source)
                        _coconut_match_set_name_chunk = _coconut_match_temp_16  #229 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ChunkPar and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, ChunkPar, 'ChunkPar', 1)  #229 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_17[0]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_2 = True  #229 (line in Coconut source)
                if _coconut_match_check_2:  #229 (line in Coconut source)
                    chunk = _coconut_match_set_name_chunk  #229 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #229 (line in Coconut source)

                    return max(map(chunkEnd, chunks), default=0) - chunkOnset(  #229 (line in Coconut source)
                        chunk)  #230 (line in Coconut source)

            if not _coconut_match_check_2:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
                if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #232 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, ChunkSeq):  #232 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ChunkSeq and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, ChunkSeq, 'ChunkSeq', 1)  #232 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #232 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_19[0]  #232 (line in Coconut source)
                            if not _coconut_match_kwargs:  #232 (line in Coconut source)
                                _coconut_match_check_2 = True  #232 (line in Coconut source)
                if _coconut_match_check_2:  #232 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #232 (line in Coconut source)

                    return sum(map(chunkDur, chunks))  #232 (line in Coconut source)

            if not _coconut_match_check_2:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
                if _coconut_match_args_len == 1:  #233 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #233 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, ChunkChord):  #233 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ChunkChord and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, ChunkChord, 'ChunkChord', 1)  #233 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #233 (line in Coconut source)
                            _coconut_match_set_name_chunks = _coconut_match_temp_21[0]  #233 (line in Coconut source)
                            if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                _coconut_match_check_2 = True  #233 (line in Coconut source)
                if _coconut_match_check_2:  #233 (line in Coconut source)
                    chunks = _coconut_match_set_name_chunks  #233 (line in Coconut source)

                    try:  #233 (line in Coconut source)
                        _coconut_tre_check_0 = chunkDur is _coconut_recursive_func_1  #233 (line in Coconut source)
                    except _coconut.NameError:  #233 (line in Coconut source)
                        _coconut_tre_check_0 = False  #233 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #233 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(chunks[0])  #233 (line in Coconut source)
                        continue  #233 (line in Coconut source)
                    else:  #233 (line in Coconut source)
                        return _coconut_tail_call_of(chunkDur)(chunks[0])  #233 (line in Coconut source)


            if not _coconut_match_check_2:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #234 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, ChunkEvent):  #234 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ChunkEvent and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, ChunkEvent, 'ChunkEvent', 1)  #234 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #234 (line in Coconut source)
                            _coconut_match_set_name_event = _coconut_match_temp_23[0]  #234 (line in Coconut source)
                            if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                _coconut_match_check_2 = True  #234 (line in Coconut source)
                if _coconut_match_check_2:  #234 (line in Coconut source)
                    event = _coconut_match_set_name_event  #234 (line in Coconut source)

                    return event.eDur  #234 (line in Coconut source)

            if not _coconut_match_check_2:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
                if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #235 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, ChunkRest):  #235 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ChunkRest and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, ChunkRest, 'ChunkRest', 2)  #235 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #235 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_25[1]  #235 (line in Coconut source)
                            if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                _coconut_match_check_2 = True  #235 (line in Coconut source)
                if _coconut_match_check_2:  #235 (line in Coconut source)
                    d = _coconut_match_set_name_d  #235 (line in Coconut source)

                    return d  #235 (line in Coconut source)



            if _coconut_match_check_2 is False:  #224 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def chunkDur', _coconut_match_args, _coconut_match_kwargs)  #224 (line in Coconut source)
            return None  #224 (line in Coconut source)

    _coconut_recursive_func_1 = chunkDur  #224 (line in Coconut source)



def _chunk_chords(chunks: _coconut.typing.Sequence[Chunk]) -> _coconut.typing.Sequence[Chunk]:  #238 (line in Coconut source)
    """With what starts and ends at the same times as chords."""  #239 (line in Coconut source)
    return [  #240 (line in Coconut source)
        ChunkChord(together) if len(together) > 1 else together[0]  #241 (line in Coconut source)
        for together in collectby(lift(_coconut_comma_op)(chunkOnset, chunkDur), chunks).values()]  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chunk_chords)  #238 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _voices(  #246 (line in Coconut source)
    follows: _coconut.typing.Callable[[Dur, Dur], bool],  #247 (line in Coconut source)
    chunks: _coconut.typing.Sequence[Chunk],  #248 (line in Coconut source)
    found: _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]=()) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]:  #249 (line in Coconut source)
    """
    Chunks, in the order that they start, as sequences: each has the first
    that's left, and then whatever can follow what it already has.
    """  #254 (line in Coconut source)
    if not chunks:  #255 (line in Coconut source)
        return found  #256 (line in Coconut source)
    ends: T.List[Dur] = [*scan(  #257 (line in Coconut source)
        lambda end, chunk: chunkEnd(chunk) if follows(end, chunkOnset(chunk)) else end,  #258 (line in Coconut source)
        chunks,  #259 (line in Coconut source)
        chunkOnset(chunks[0])),]  #260 (line in Coconut source)
    taken = [follows(end, chunkOnset(chunk)) for end, chunk in zip(ends, chunks)]  #262 (line in Coconut source)
    voice = [chunk for chunk, is_in in zip(chunks, taken) if is_in]  #263 (line in Coconut source)
    others = [chunk for chunk, is_in in zip(chunks, taken) if not is_in]  #264 (line in Coconut source)
    return _coconut_tail_call_of(_voices)(follows, others, (*found, voice))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_voices)  #246 (line in Coconut source)


def _with_rests(chunks: _coconut.typing.Sequence[Chunk]) -> _coconut.typing.Sequence[Chunk]:  #268 (line in Coconut source)
    """A sequence with the rests between what's in it."""  #269 (line in Coconut source)
    return [  #270 (line in Coconut source)
        chunk  #271 (line in Coconut source)
        for before, after in zip([None, *chunks], chunks)  #272 (line in Coconut source)
        for chunk in (  #273 (line in Coconut source)
            [after,] if before is None or chunkEnd(before) == chunkOnset(after)  #274 (line in Coconut source)
            else [  #275 (line in Coconut source)
                ChunkRest(chunkEnd(before), chunkOnset(after) - chunkEnd(before)), after])]  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_rests)  #268 (line in Coconut source)


def _joined(voices: _coconut.typing.Sequence[_coconut.typing.Sequence[Chunk]]) -> _coconut.typing.Sequence[Chunk]:  #282 (line in Coconut source)
    return [ChunkSeq(voice) if len(voice) > 1 else voice[0] for voice in voices]  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #282 (line in Coconut source)


def chunkEvents(events: Performance) -> Chunk:  #287 (line in Coconut source)
    """
    chunkEvents :: [MEvent] -> Chunk
    -- chords, then melodies of notes that follow each other, and then those
    --  with rests between them
    """  #292 (line in Coconut source)
    return (  #293 (line in Coconut source)
        (ChunkPar)(  #304 (line in Coconut source)
        (_joined)(  #303 (line in Coconut source)
        (list)(  #302 (line in Coconut source)
        (map)(_with_rests,  #301 (line in Coconut source)
        (_voices)((_coconut.operator.le),  #300 (line in Coconut source)
        (_joined)(  #299 (line in Coconut source)
        (_voices)((_coconut.operator.eq),  #298 (line in Coconut source)
        (_chunk_chords)(  #297 (line in Coconut source)
        (list)(  #296 (line in Coconut source)
        (map)(ChunkEvent,  #295 (line in Coconut source)
        (sorted)(events, key=lift(_coconut_comma_op)(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), ((lambda _coconut_obj: _coconut_obj.ePitch) if TYPE_CHECKING else _coconut.operator.attrgetter("ePitch")))))))))))))))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunkEvents)  #287 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def chunkToMusic(chunk: Chunk) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #307 (line in Coconut source)
        """
    chunkToMusic :: Chunk -> Music (Pitch, Volume)
    """  #307 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #307 (line in Coconut source)
            if _coconut.isinstance(chunk, ChunkEvent) or _coconut.isinstance(chunk, ChunkRest) or _coconut.isinstance(chunk, ChunkSeq) or _coconut.isinstance(chunk, ChunkChord) or _coconut.isinstance(chunk, ChunkPar):  #307 (line in Coconut source)
                pass  #307 (line in Coconut source)
            else:  #307 (line in Coconut source)
                _coconut.match_must_be_total(chunk)  #307 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkEvent):  #313 (line in Coconut source)
            event = chunk.event  #313 (line in Coconut source)
            return note(event.eDur / 2, (pitch(event.ePitch), event.eVol))  #313 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkRest):  #314 (line in Coconut source)
            d = chunk.d  #314 (line in Coconut source)
            return rest(Rational(d) / 2)  #314 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkSeq):  #315 (line in Coconut source)
            _coconut_case_chunks_6 = chunk.chunks  #315 (line in Coconut source)
            return line(map(chunkToMusic, _coconut_case_chunks_6))  #315 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkChord):  #316 (line in Coconut source)
            _coconut_case_chunks_7 = chunk.chunks  #316 (line in Coconut source)
            return chord(map(chunkToMusic, _coconut_case_chunks_7))  #316 (line in Coconut source)
        if _coconut.isinstance(chunk, ChunkPar):  #317 (line in Coconut source)
            _coconut_case_chunks_8 = chunk.chunks  #317 (line in Coconut source)
            return chord(  #317 (line in Coconut source)
                (offset(Rational(chunkOnset(c)) / 2, chunkToMusic(c)) for c in _coconut_case_chunks_8))  #318 (line in Coconut source)


        raise _coconut.NotImplementedError  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('1 chunk', {"chunk": 'Chunk', "return": 'Music[(_coconut.typing.Tuple[Pitch, Volume])]'})  #307 (line in Coconut source)
    def chunkToMusic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
        """
    chunkToMusic :: Chunk -> Music (Pitch, Volume)
    """  #307 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        # (a whole note takes 2 seconds, unless something else is said)
        if not _coconut_match_check_3:  #313 (line in Coconut source)
            if _coconut_match_args_len == 1:  #313 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, ChunkEvent):  #313 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is ChunkEvent and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, ChunkEvent, 'ChunkEvent', 1)  #313 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_27[0]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_3 = True  #313 (line in Coconut source)
            if _coconut_match_check_3:  #313 (line in Coconut source)
                event = _coconut_match_set_name_event  #313 (line in Coconut source)

                return _coconut_tail_call_of(note)(event.eDur / 2, (pitch(event.ePitch), event.eVol))  #313 (line in Coconut source)

        if not _coconut_match_check_3:  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, ChunkRest):  #314 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is ChunkRest and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, ChunkRest, 'ChunkRest', 2)  #314 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_29[1]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_3 = True  #314 (line in Coconut source)
            if _coconut_match_check_3:  #314 (line in Coconut source)
                d = _coconut_match_set_name_d  #314 (line in Coconut source)

                return _coconut_tail_call_of(rest)(Rational(d) / 2)  #314 (line in Coconut source)

        if not _coconut_match_check_3:  #315 (line in Coconut source)
            if _coconut_match_args_len == 1:  #315 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, ChunkSeq):  #315 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is ChunkSeq and _coconut.len(_coconut_match_temp_30) == 1 else _coconut_match_data_fields(_coconut_match_temp_30, ChunkSeq, 'ChunkSeq', 1)  #315 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_31[0]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_3 = True  #315 (line in Coconut source)
            if _coconut_match_check_3:  #315 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #315 (line in Coconut source)

                return _coconut_tail_call_of(line)(map(chunkToMusic, chunks))  #315 (line in Coconut source)

        if not _coconut_match_check_3:  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ChunkChord):  #316 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is ChunkChord and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, ChunkChord, 'ChunkChord', 1)  #316 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_33[0]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_3 = True  #316 (line in Coconut source)
            if _coconut_match_check_3:  #316 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #316 (line in Coconut source)

                return _coconut_tail_call_of(chord)(map(chunkToMusic, chunks))  #316 (line in Coconut source)

        if not _coconut_match_check_3:  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, ChunkPar):  #317 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is ChunkPar and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, ChunkPar, 'ChunkPar', 1)  #317 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_chunks = _coconut_match_temp_35[0]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_3 = True  #317 (line in Coconut source)
            if _coconut_match_check_3:  #317 (line in Coconut source)
                chunks = _coconut_match_set_name_chunks  #317 (line in Coconut source)

                return _coconut_tail_call_of(chord)(  #317 (line in Coconut source)
                    (offset(Rational(chunkOnset(c)) / 2, chunkToMusic(c)) for c in chunks))  #318 (line in Coconut source)



        if _coconut_match_check_3 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def chunkToMusic', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




@_coconut_tco  #322 (line in Coconut source)
def restructure(music: Music[T.Any]) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #322 (line in Coconut source)
    """
    restructure :: ToMusic1 a => Music a -> Music (Pitch, Volume)
    -- the same notes, as melodies and chords
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(chord)(  #327 (line in Coconut source)
        (instrument(name, removeZeros(chunkToMusic(chunkEvents(events))))  #328 (line in Coconut source)
        for name, events in splitByInst(perform(music))))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restructure)  #322 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def fromMidi2(midi: Midi) -> Music[(_coconut.typing.Tuple[Pitch, Volume])]:  #333 (line in Coconut source)
    """
    fromMidi2 :: Midi -> Music (Pitch, Volume)
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(restructure)(fromMidi(midi))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMidi2)  #333 (line in Coconut source)


__all__ = [  #340 (line in Coconut source)
    "fromMidi",  #341 (line in Coconut source)
    "Chunk",  #342 (line in Coconut source)
    "ChunkPar",  #343 (line in Coconut source)
    "ChunkSeq",  #344 (line in Coconut source)
    "ChunkChord",  #345 (line in Coconut source)
    "ChunkEvent",  #346 (line in Coconut source)
    "ChunkRest",  #347 (line in Coconut source)
    "chunkOnset",  #348 (line in Coconut source)
    "chunkEnd",  #349 (line in Coconut source)
    "chunkDur",  #350 (line in Coconut source)
    "chunkEvents",  #351 (line in Coconut source)
    "chunkToMusic",  #352 (line in Coconut source)
    "restructure",  #353 (line in Coconut source)
    "fromMidi2"]  #354 (line in Coconut source)
