#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe56dfa92

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_midi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Codec.Midi, Codec.Wav, and Data.Audio (the HCodecs package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import struct  #3 (line in Coconut source)
import wave  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import Left  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import read  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.Codec.Midi import ChannelPrefix  #10 (line in Coconut source)
from prelude.Codec.Midi import ChannelPressure  #10 (line in Coconut source)
from prelude.Codec.Midi import ControlChange  #10 (line in Coconut source)
from prelude.Codec.Midi import Copyright  #10 (line in Coconut source)
from prelude.Codec.Midi import KeyPressure  #10 (line in Coconut source)
from prelude.Codec.Midi import KeySignature  #10 (line in Coconut source)
from prelude.Codec.Midi import Message  #10 (line in Coconut source)
from prelude.Codec.Midi import Midi  #10 (line in Coconut source)
from prelude.Codec.Midi import MultiPattern  #10 (line in Coconut source)
from prelude.Codec.Midi import MultiTrack  #10 (line in Coconut source)
from prelude.Codec.Midi import NoteOff  #10 (line in Coconut source)
from prelude.Codec.Midi import NoteOn  #10 (line in Coconut source)
from prelude.Codec.Midi import PitchWheel  #10 (line in Coconut source)
from prelude.Codec.Midi import ProgramChange  #10 (line in Coconut source)
from prelude.Codec.Midi import Reserved  #10 (line in Coconut source)
from prelude.Codec.Midi import SMPTEOffset  #10 (line in Coconut source)
from prelude.Codec.Midi import SequenceNumber  #10 (line in Coconut source)
from prelude.Codec.Midi import SingleTrack  #10 (line in Coconut source)
from prelude.Codec.Midi import Sysex  #10 (line in Coconut source)
from prelude.Codec.Midi import TempoChange  #10 (line in Coconut source)
from prelude.Codec.Midi import Text  #10 (line in Coconut source)
from prelude.Codec.Midi import TicksPerBeat  #10 (line in Coconut source)
from prelude.Codec.Midi import TicksPerSecond  #10 (line in Coconut source)
from prelude.Codec.Midi import TimeSignature  #10 (line in Coconut source)
from prelude.Codec.Midi import TrackEnd  #10 (line in Coconut source)
from prelude.Codec.Midi import TrackName  #10 (line in Coconut source)
from prelude.Codec.Midi import buildMessage  #10 (line in Coconut source)
from prelude.Codec.Midi import buildMidi  #10 (line in Coconut source)
from prelude.Codec.Midi import exportFile  #10 (line in Coconut source)
from prelude.Codec.Midi import fromAbsTime  #10 (line in Coconut source)
from prelude.Codec.Midi import fromRealTime  #10 (line in Coconut source)
from prelude.Codec.Midi import importFile  #10 (line in Coconut source)
from prelude.Codec.Midi import isChannelMessage  #10 (line in Coconut source)
from prelude.Codec.Midi import isMetaMessage  #10 (line in Coconut source)
from prelude.Codec.Midi import isSysexMessage  #10 (line in Coconut source)
from prelude.Codec.Midi import merge  #10 (line in Coconut source)
from prelude.Codec.Midi import parseMidi  #10 (line in Coconut source)
from prelude.Codec.Midi import toAbsTime  #10 (line in Coconut source)
from prelude.Codec.Midi import toRealTime  #10 (line in Coconut source)
from prelude.Codec.Midi import toSingleTrack  #10 (line in Coconut source)
import prelude.Codec.Wav as Wav  #52 (line in Coconut source)
from prelude.Data.Audio import Audio  #53 (line in Coconut source)
from prelude.Data.Audio import convert  #53 (line in Coconut source)
from prelude.Data.Audio import fromSample  #53 (line in Coconut source)
from prelude.Data.Audio import sampleArray  #53 (line in Coconut source)
from prelude.Data.Audio import sampleType  #53 (line in Coconut source)
from prelude.Data.Audio import toSample  #53 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #61 (line in Coconut source)
from prelude.Data.Int import Int16  #62 (line in Coconut source)
from prelude.Data.Int import Int32  #62 (line in Coconut source)
from prelude.Data.Word import Word8  #63 (line in Coconut source)

messages: _coconut.typing.Sequence[Message] = [  #65 (line in Coconut source)
    NoteOff(1, 60, 64),  #66 (line in Coconut source)
    NoteOn(15, 127, 1),  #67 (line in Coconut source)
    KeyPressure(0, 1, 2),  #68 (line in Coconut source)
    ControlChange(2, 7, 100),  #69 (line in Coconut source)
    ProgramChange(9, 5),  #70 (line in Coconut source)
    ChannelPressure(3, 77),  #71 (line in Coconut source)
    PitchWheel(4, 8192 + 5),  #72 (line in Coconut source)
    SequenceNumber(258),  #73 (line in Coconut source)
    Text("caf\xe9"),  #74 (line in Coconut source)
    Copyright("c" * 200),  #75 (line in Coconut source)
    TrackName(""),  #76 (line in Coconut source)
    ChannelPrefix(3),  #77 (line in Coconut source)
    TempoChange(500000),  #78 (line in Coconut source)
    SMPTEOffset(1, 2, 3, 4, 5),  #79 (line in Coconut source)
    TimeSignature(6, 3, 24, 8),  #80 (line in Coconut source)
    KeySignature(-3, 1),  #81 (line in Coconut source)
    Reserved(0x60, b"abc"),  #82 (line in Coconut source)
    Sysex(0xf0, b"\x01\x02\xf7")]  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
tune = Midi(MultiTrack(), TicksPerBeat(96), [  #85 (line in Coconut source)
    [*((i * 100, m) for i, m in enumerate(messages)), (0, TrackEnd())],  #86 (line in Coconut source)
    [(20000, NoteOn(0, 60, 80)), (300000, NoteOff(0, 60, 0)), (0, TrackEnd())]])  #87 (line in Coconut source)


def test_round_trips() -> None:  #91 (line in Coconut source)
    assert parseMidi(toLazyByteString(buildMidi(tune))) == Right(tune)  #92 (line in Coconut source)
    timed = Midi(SingleTrack(), TicksPerSecond(25, 40), [[(0, TrackEnd()),],])  #93 (line in Coconut source)
    assert parseMidi(toLazyByteString(buildMidi(timed))) == Right(timed)  #94 (line in Coconut source)
    assert toLazyByteString(buildMidi(timed))[12:14] == bytes([256 - 25, 40])  #95 (line in Coconut source)
    assert [read(show(m), Message) for m in messages if not (isinstance)(m, (Reserved, Sysex))] == [  #96 (line in Coconut source)
        m for m in messages if not (isinstance)(m, (Reserved, Sysex))]  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_round_trips)  #91 (line in Coconut source)


def test_bytes() -> None:  #101 (line in Coconut source)
    assert toLazyByteString(buildMessage(PitchWheel(1, 0x2005))) == b"\xe1\x05\x40"  #102 (line in Coconut source)
    assert (  #103 (line in Coconut source)
        toLazyByteString(buildMessage(TempoChange(500000)))  #104 (line in Coconut source)
        == b"\xff\x51\x03\x07\xa1\x20")  #105 (line in Coconut source)
    # the example in the specification: with running status, where only the
    # first of some messages of one kind says so
    data = (  #109 (line in Coconut source)
        b"MThd\x00\x00\x00\x06\x00\x00\x00\x01\x00\x60MTrk\x00\x00\x00\x3b" +  #110 (line in Coconut source)
        b"\x00\xff\x58\x04\x04\x02\x18\x08\x00\xff\x51\x03\x07\xa1\x20" +  #111 (line in Coconut source)
        b"\x00\xc0\x05\x00\xc1\x2e\x00\xc2\x46\x00\x92\x30\x60\x00\x3c\x60\x60\x91\x43\x40" +  #112 (line in Coconut source)
        b"\x60\x90\x4c\x20\x81\x40\x82\x30\x40\x00\x3c\x40\x00\x81\x43\x40\x00\x80\x4c\x40\x00\xff\x2f\x00")  #113 (line in Coconut source)
    _coconut_case_match_to_0 = parseMidi(data)  #115 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #116 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut.unmatched  #116 (line in Coconut source)
        _coconut_match_set_name_division = _coconut.unmatched  #116 (line in Coconut source)
        _coconut_match_set_name_track = _coconut.unmatched  #116 (line in Coconut source)
        kind = _coconut.unmatched  #116 (line in Coconut source)
        division = _coconut.unmatched  #116 (line in Coconut source)
        track = _coconut.unmatched  #116 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #116 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #116 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #116 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Midi if TYPE_CHECKING or _coconut_type(Midi) is _coconut_type else _coconut_checkable(Midi)):  #116 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Midi, 'Midi', 3)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #116 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_2[0]  #116 (line in Coconut source)
                    _coconut_match_set_name_division = _coconut_match_temp_2[1]  #116 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[2]  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #116 (line in Coconut source)
                        _coconut_match_set_name_track = _coconut_match_temp_3[0]  #116 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #116 (line in Coconut source)
    if _coconut_case_match_check_0:  #116 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #116 (line in Coconut source)
        division = _coconut_match_set_name_division  #116 (line in Coconut source)
        track = _coconut_match_set_name_track  #116 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #116 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right(Midi(kind, division, [track]))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
        assert (kind, division) == (SingleTrack(), TicksPerBeat(96))  #117 (line in Coconut source)
        assert track[5:9] == [  #118 (line in Coconut source)
            (0, NoteOn(2, 48, 96)),  #119 (line in Coconut source)
            (0, NoteOn(2, 60, 96)),  #120 (line in Coconut source)
            (96, NoteOn(1, 67, 64)),  #121 (line in Coconut source)
            (96, NoteOn(0, 76, 32))]  #122 (line in Coconut source)
        assert toAbsTime(track)[-1] == (384, TrackEnd())  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
        other = _coconut_case_match_to_0  #125 (line in Coconut source)
        assert False, other  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes)  #101 (line in Coconut source)


@pytest.mark.parametrize("data, reason", [  #129 (line in Coconut source)
    (b"", "MThd"),  #130 (line in Coconut source)
    (b"MThd\x00\x00\x00\x06\x00\x00", "too early"),  #131 (line in Coconut source)
    (b"MThd\x00\x00\x00\x06\x00\x07\x00\x00\x00\x60", "Invalid"),  #132 (line in Coconut source)
    (b"MThd\x00\x00\x00\x06\x00\x01\x00\x01\x00\x60", "Invalid"), (  #133 (line in Coconut source)
        b"MThd\x00\x00\x00\x06\x00\x00\x00\x01\x00\x60MTrk\x00\x00\x00\x02\x00\x40",  #135 (line in Coconut source)
        "no kind of message"),  #136 (line in Coconut source)
    (b"MThd\x00\x00\x00\x06\x00\x00\x00\x01\x00\x60MTrk\x00\x00\x00\x02\x00\xf4", "244")])  #138 (line in Coconut source)
@_coconut_lazy_annotated  #140 (line in Coconut source)
def test_invalid(data, reason) -> None:  #140 (line in Coconut source)
    _coconut_case_match_to_1 = parseMidi(data)  #141 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #142 (line in Coconut source)
    if TYPE_CHECKING:  #142 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #142 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #142 (line in Coconut source)
        err = _coconut.unmatched  #142 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #142 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #142 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_4[0]  #142 (line in Coconut source)
            _coconut_case_match_check_1 = True  #142 (line in Coconut source)
    if _coconut_case_match_check_1:  #142 (line in Coconut source)
        err = _coconut_match_set_name_err  #142 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #142 (line in Coconut source)
        assert reason in err, TYPE_CHECKING or _coconut_assert_msg('reason in err', 'reason', reason, 'err', err)  #143 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #144 (line in Coconut source)
            _coconut_match_set_name_midi = _coconut.unmatched  #144 (line in Coconut source)
            midi = _coconut.unmatched  #144 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #144 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #144 (line in Coconut source)
                _coconut_match_set_name_midi = _coconut_match_temp_5[0]  #144 (line in Coconut source)
                _coconut_case_match_check_1 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_1:  #144 (line in Coconut source)
            midi = _coconut_match_set_name_midi  #144 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #144 (line in Coconut source)
            assert False, midi  #145 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #141 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #141 (line in Coconut source)
                _coconut.match_already_handled()  #141 (line in Coconut source)
            else:  #141 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #141 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #141 (line in Coconut source)


def test_kinds() -> None:  #148 (line in Coconut source)
    assert [isChannelMessage(m) for m in messages] == [  #149 (line in Coconut source)
        i < 7 for i in range(len(messages))]  #150 (line in Coconut source)
    assert [isMetaMessage(m) for m in messages] == [  #152 (line in Coconut source)
        7 <= i < 17 for i in range(len(messages))]  #153 (line in Coconut source)
    assert isSysexMessage(messages[-1])  #155 (line in Coconut source)
    assert show(SingleTrack()) == "SingleTrack"  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kinds)  #148 (line in Coconut source)


def test_tracks() -> None:  #159 (line in Coconut source)
    one = [(0, NoteOn(0, 1, 1)), (10, NoteOff(0, 1, 1)), (0, TrackEnd())]  #160 (line in Coconut source)
    two = [(5, NoteOn(1, 2, 1)), (5, NoteOff(1, 2, 1)), (0, TrackEnd())]  #161 (line in Coconut source)
    both = [  #162 (line in Coconut source)
        (0, NoteOn(0, 1, 1)),  #163 (line in Coconut source)
        (5, NoteOn(1, 2, 1)),  #164 (line in Coconut source)
        (5, NoteOff(0, 1, 1)),  #165 (line in Coconut source)
        (0, NoteOff(1, 2, 1)),  #166 (line in Coconut source)
        (0, TrackEnd())]  #167 (line in Coconut source)
    assert merge(one, two) == both  #169 (line in Coconut source)
    assert fromAbsTime(toAbsTime(both)) == both  #170 (line in Coconut source)
    assert toSingleTrack(Midi(MultiTrack(), TicksPerBeat(1), [one, two])) == Midi(  #171 (line in Coconut source)
        SingleTrack(), TicksPerBeat(1), [both,])  #172 (line in Coconut source)
    assert toSingleTrack(Midi(MultiPattern(), TicksPerBeat(1), [one, two])).tracks == [  #174 (line in Coconut source)
        [*one[:-1], *two],]  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tracks)  #159 (line in Coconut source)


def test_real_time() -> None:  #179 (line in Coconut source)
    track = [(96, NoteOn(0, 1, 1)), (96, TempoChange(1000000)), (96, NoteOff(0, 1, 1))]  #180 (line in Coconut source)
    timed = toRealTime(TicksPerBeat(96), track)  #181 (line in Coconut source)
    # (as in Haskell, the time before a change of tempo is at the new one)
    assert [when for when, _ in timed] == pytest.approx([0.5, 1.0, 1.0])  #183 (line in Coconut source)
    assert fromRealTime(TicksPerBeat(96), timed) == track  #184 (line in Coconut source)
    assert [when for when, _ in toRealTime(TicksPerSecond(25, 40), track)] == [0.096,] * 3  #185 (line in Coconut source)
    assert (  #186 (line in Coconut source)
        fromRealTime(TicksPerSecond(25, 40), toRealTime(TicksPerSecond(25, 40), track))  #187 (line in Coconut source)
        == track)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_real_time)  #179 (line in Coconut source)


def test_files(tmp_path) -> None:  #192 (line in Coconut source)
    path = str(tmp_path / "x.mid")  #193 (line in Coconut source)
    unIO(exportFile(path, tune))  #194 (line in Coconut source)
    assert unIO(importFile(path)) == Right(tune)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #192 (line in Coconut source)


def test_samples() -> None:  #198 (line in Coconut source)
    assert [fromSample(Int16, x) for x in (-1, 0, 0.5, 1, 7)] == [  #199 (line in Coconut source)
        -32768, 0, 16384, 32767, 32767]  #200 (line in Coconut source)
    assert [fromSample(Word8, x) for x in (-1, 0, 0.5, 1)] == [0, 128, 192, 255]  #202 (line in Coconut source)
    assert (  #203 (line in Coconut source)
        toSample(Int16(16384)) == 0.5  #204 (line in Coconut source)
        and toSample(Word8(0)) == -1  #205 (line in Coconut source)
        and toSample(0.25) == 0.25)  #206 (line in Coconut source)
    assert list(convert(Int32, sampleArray(Int16, [1, -2]))) == [65536, -131072]  #208 (line in Coconut source)
    assert sampleType(sampleArray(Int16, [])) is Int16  #209 (line in Coconut source)
    assert show(Audio(8000, 2, sampleArray(Int16, [1, 2]))) == (  #210 (line in Coconut source)
        "Sample Rate: 8000\nChannel Number: 2\nSample Data Array Bounds: (0,1)")  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_samples)  #198 (line in Coconut source)


def test_wav(tmp_path) -> None:  #215 (line in Coconut source)
    path = str(tmp_path / "x.wav")  #216 (line in Coconut source)
    sound = Audio(8000, 2, sampleArray(Int16, [0, 1, -1, 32767, -32768, 5]))  #217 (line in Coconut source)
    unIO(Wav.exportFile(path, sound))  #218 (line in Coconut source)
    # as Python's own module sees it
    with wave.open(path, "rb") as f:  #220 (line in Coconut source)
        assert (  #221 (line in Coconut source)
            (f.getnchannels(), f.getsampwidth(), f.getframerate(), f.getnframes())  #222 (line in Coconut source)
            == (2, 2, 8000, 3))  #223 (line in Coconut source)
        assert struct.unpack("<6h", f.readframes(3)) == tuple(sound.sampleData)  #225 (line in Coconut source)
    assert unIO(Wav.importFile(Int16, path)) == Right(sound)  #226 (line in Coconut source)
    _coconut_case_match_to_2 = unIO(Wav.importFile(Int32, path))  #227 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #228 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #228 (line in Coconut source)
        _coconut_match_set_name_wider = _coconut.unmatched  #228 (line in Coconut source)
        wider = _coconut.unmatched  #228 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #228 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #228 (line in Coconut source)
            _coconut_match_set_name_wider = _coconut_match_temp_6[0]  #228 (line in Coconut source)
            _coconut_case_match_check_2 = True  #228 (line in Coconut source)
    if _coconut_case_match_check_2:  #228 (line in Coconut source)
        wider = _coconut_match_set_name_wider  #228 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #228 (line in Coconut source)
        assert list(wider.sampleData) == [x * 65536 for x in sound.sampleData]  #229 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            other = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #230 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #230 (line in Coconut source)
        other = _coconut_case_match_to_2  #230 (line in Coconut source)
        assert False, other  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wav)  #215 (line in Coconut source)


def test_other_wavs(tmp_path) -> None:  #234 (line in Coconut source)
    path = str(tmp_path / "x.wav")  #235 (line in Coconut source)
    with wave.open(path, "wb") as f:  #236 (line in Coconut source)
        f.setnchannels(1)  #237 (line in Coconut source)
        f.setsampwidth(3)  #238 (line in Coconut source)
        f.setframerate(44100)  #239 (line in Coconut source)
        f.writeframes(b"\x01\x02\x03\xff\xff\xff\x00\x00\x80")  #240 (line in Coconut source)
    _coconut_case_match_to_3 = unIO(Wav.importFile(Int32, path))  #241 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #242 (line in Coconut source)
    if TYPE_CHECKING:  #242 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #242 (line in Coconut source)
        _coconut_match_set_name_audio = _coconut.unmatched  #242 (line in Coconut source)
        audio = _coconut.unmatched  #242 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #242 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #242 (line in Coconut source)
            _coconut_match_set_name_audio = _coconut_match_temp_7[0]  #242 (line in Coconut source)
            _coconut_case_match_check_3 = True  #242 (line in Coconut source)
    if _coconut_case_match_check_3:  #242 (line in Coconut source)
        audio = _coconut_match_set_name_audio  #242 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #242 (line in Coconut source)
        assert list(audio.sampleData) == [0x03020100, -256, -0x80000000]  #243 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            other = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #244 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #244 (line in Coconut source)
        other = _coconut_case_match_to_3  #244 (line in Coconut source)
        assert False, other  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_wavs)  #234 (line in Coconut source)


def test_wavs_of_floats() -> None:  #248 (line in Coconut source)
    # after a part of an odd size that isn't known
    floats = struct.pack("<2f", 0.5, -0.25)  #250 (line in Coconut source)
    data = (  #251 (line in Coconut source)
        b"RIFF\x00\x00\x00\x00WAVEodd \x03\x00\x00\x00abc\x00fmt \x10\x00\x00\x00"  #252 (line in Coconut source)
        + struct.pack(  #253 (line in Coconut source)
            "<HHIIHH", 3, 1, 8000, 32000, 4, 32  #254 (line in Coconut source)
        ) + b"data\x08\x00\x00\x00" + floats)  #255 (line in Coconut source)
    _coconut_case_match_to_4 = Wav.parseWav(float, data)  #257 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #258 (line in Coconut source)
    if TYPE_CHECKING:  #258 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #258 (line in Coconut source)
        _coconut_match_set_name_audio = _coconut.unmatched  #258 (line in Coconut source)
        audio = _coconut.unmatched  #258 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #258 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #258 (line in Coconut source)
            _coconut_match_set_name_audio = _coconut_match_temp_8[0]  #258 (line in Coconut source)
            _coconut_case_match_check_4 = True  #258 (line in Coconut source)
    if _coconut_case_match_check_4:  #258 (line in Coconut source)
        audio = _coconut_match_set_name_audio  #258 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #258 (line in Coconut source)
        assert list(audio.sampleData) == [0.5, -0.25]  #259 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #260 (line in Coconut source)
        if TYPE_CHECKING:  #260 (line in Coconut source)
            other = _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #260 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #260 (line in Coconut source)
        other = _coconut_case_match_to_4  #260 (line in Coconut source)
        assert False, other  #261 (line in Coconut source)
    assert Wav.parseWav(Int16, b"RIFX") == Left("it isn't a WAVE file")  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wavs_of_floats)  #248 (line in Coconut source)
