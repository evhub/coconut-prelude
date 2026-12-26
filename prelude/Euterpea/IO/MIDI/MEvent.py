#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9d9ceefe

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Euterpea/IO/MIDI/MEvent.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Euterpea.IO.MIDI.MEvent (the Euterpea package): music as it's performed,
which is a list of when each note is played, and how.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import heapq as _heapq  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.num import Rational  #9 (line in Coconut source)
from prelude.base.num import round  #9 (line in Coconut source)
from prelude.Euterpea.Music import MF  #10 (line in Coconut source)
from prelude.Euterpea.Music import MP  #10 (line in Coconut source)
from prelude.Euterpea.Music import NF  #10 (line in Coconut source)
from prelude.Euterpea.Music import P  #10 (line in Coconut source)
from prelude.Euterpea.Music import PP  #10 (line in Coconut source)
from prelude.Euterpea.Music import PPP  #10 (line in Coconut source)
from prelude.Euterpea.Music import SF  #10 (line in Coconut source)
from prelude.Euterpea.Music import AbsPitch  #10 (line in Coconut source)
from prelude.Euterpea.Music import Accelerando  #10 (line in Coconut source)
from prelude.Euterpea.Music import Accent  #10 (line in Coconut source)
from prelude.Euterpea.Music import AcousticGrandPiano  #10 (line in Coconut source)
from prelude.Euterpea.Music import Art  #10 (line in Coconut source)
from prelude.Euterpea.Music import Control  #10 (line in Coconut source)
from prelude.Euterpea.Music import Crescendo  #10 (line in Coconut source)
from prelude.Euterpea.Music import Diminuendo  #10 (line in Coconut source)
from prelude.Euterpea.Music import Dur  #10 (line in Coconut source)
from prelude.Euterpea.Music import Dyn  #10 (line in Coconut source)
from prelude.Euterpea.Music import FF  #10 (line in Coconut source)
from prelude.Euterpea.Music import FFF  #10 (line in Coconut source)
from prelude.Euterpea.Music import Forever  #10 (line in Coconut source)
from prelude.Euterpea.Music import Instrument  #10 (line in Coconut source)
from prelude.Euterpea.Music import InstrumentName  #10 (line in Coconut source)
from prelude.Euterpea.Music import Legato  #10 (line in Coconut source)
from prelude.Euterpea.Music import Loudness  #10 (line in Coconut source)
from prelude.Euterpea.Music import Modify  #10 (line in Coconut source)
from prelude.Euterpea.Music import Music  #10 (line in Coconut source)
from prelude.Euterpea.Music import Music1  #10 (line in Coconut source)
from prelude.Euterpea.Music import Note  #10 (line in Coconut source)
from prelude.Euterpea.Music import Note1  #10 (line in Coconut source)
from prelude.Euterpea.Music import NoteAttribute  #10 (line in Coconut source)
from prelude.Euterpea.Music import OfStdLoudness  #10 (line in Coconut source)
from prelude.Euterpea.Music import OfTempo  #10 (line in Coconut source)
from prelude.Euterpea.Music import OfVolume  #10 (line in Coconut source)
from prelude.Euterpea.Music import Par  #10 (line in Coconut source)
from prelude.Euterpea.Music import Params  #10 (line in Coconut source)
from prelude.Euterpea.Music import Phrase  #10 (line in Coconut source)
from prelude.Euterpea.Music import PhraseAttribute  #10 (line in Coconut source)
from prelude.Euterpea.Music import Prim  #10 (line in Coconut source)
from prelude.Euterpea.Music import Rest  #10 (line in Coconut source)
from prelude.Euterpea.Music import Ritardando  #10 (line in Coconut source)
from prelude.Euterpea.Music import Seq  #10 (line in Coconut source)
from prelude.Euterpea.Music import Slurred  #10 (line in Coconut source)
from prelude.Euterpea.Music import Staccato  #10 (line in Coconut source)
from prelude.Euterpea.Music import StdLoudness  #10 (line in Coconut source)
from prelude.Euterpea.Music import Tmp  #10 (line in Coconut source)
from prelude.Euterpea.Music import Transpose  #10 (line in Coconut source)
from prelude.Euterpea.Music import Volume  #10 (line in Coconut source)
from prelude.Euterpea.Music import _parts_of  #10 (line in Coconut source)
from prelude.Euterpea.Music import _sequence_of  #10 (line in Coconut source)
from prelude.Euterpea.Music import absPitch  #10 (line in Coconut source)
from prelude.Euterpea.Music import qn  #10 (line in Coconut source)
from prelude.Euterpea.Music import toMusic1  #10 (line in Coconut source)


#: in seconds
if TYPE_CHECKING:  #67 (line in Coconut source)
    PTime = _coconut.TypeAliasType("PTime", 'Rational')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    PTime = _coconut_type_alias('PTime', 'Rational', _coconut.globals())  #67 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    DurT = _coconut.TypeAliasType("DurT", 'Rational')  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    DurT = _coconut_type_alias('DurT', 'Rational', _coconut.globals())  #68 (line in Coconut source)



class MEvent(_coconut.NamedTuple("MEvent", [("eTime", 'PTime'), ("eInst", 'InstrumentName'), ("ePitch", 'AbsPitch'), ("eDur", 'DurT'), ("eVol", 'Volume'), ("eParams", '_coconut.typing.Sequence[float]')])):  #71 (line in Coconut source)
    """
    data MEvent = MEvent { eTime :: PTime, eInst :: InstrumentName, ePitch :: AbsPitch, eDur :: DurT, eVol :: Volume, eParams :: [Double] }
    -- one note
    """  #82 (line in Coconut source)


    #: type Performance = [MEvent]
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('eTime', 'eInst', 'ePitch', 'eDur', 'eVol', 'eParams')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        eTime: PTime  #71 (line in Coconut source)
        eInst: InstrumentName  #71 (line in Coconut source)
        ePitch: AbsPitch  #71 (line in Coconut source)
        eDur: DurT  #71 (line in Coconut source)
        eVol: Volume  #71 (line in Coconut source)
        eParams: _coconut.typing.Sequence[float]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eTime, eInst, ePitch, eDur, eVol, eParams,) = _coconut.data_field_getters(6)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls,  #71 (line in Coconut source)
        eTime: PTime,  #72 (line in Coconut source)
        eInst: InstrumentName,  #73 (line in Coconut source)
        ePitch: AbsPitch,  #74 (line in Coconut source)
        eDur: DurT,  #75 (line in Coconut source)
        eVol: Volume,  #76 (line in Coconut source)
        eParams: _coconut.typing.Sequence[float]=()):  #77 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (eTime, eInst, ePitch, eDur, eVol, eParams))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {5: __new__.__defaults__[0]}  #71 (line in Coconut source)
        _field_defaults = {"eParams": __new__.__defaults__[0]}  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eTime', 'eInst', 'ePitch', 'eDur', 'eVol', 'eParams'))  #71 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    Performance = _coconut.TypeAliasType("Performance", '_coconut.typing.Sequence[MEvent]')  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    Performance = _coconut_type_alias('Performance', '_coconut.typing.Sequence[MEvent]', _coconut.globals())  #86 (line in Coconut source)



class MContext(_coconut.NamedTuple("MContext", [("mcTime", 'PTime'), ("mcInst", 'InstrumentName'), ("mcDur", 'DurT'), ("mcVol", 'Volume'), ("mcTranspose", 'AbsPitch')])):  #89 (line in Coconut source)
    """
    data MContext = MContext { mcTime :: PTime, mcInst :: InstrumentName, mcDur :: DurT, mcVol :: Volume }
    -- what holds where some music is: the time, the instrument, how many
    --  seconds a whole note takes, the volume, and the transposition
    """  #100 (line in Coconut source)


    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('mcTime', 'mcInst', 'mcDur', 'mcVol', 'mcTranspose')  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        mcTime: PTime  #89 (line in Coconut source)
        mcInst: InstrumentName  #89 (line in Coconut source)
        mcDur: DurT  #89 (line in Coconut source)
        mcVol: Volume  #89 (line in Coconut source)
        mcTranspose: AbsPitch  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mcTime, mcInst, mcDur, mcVol, mcTranspose,) = _coconut.data_field_getters(5)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    def __new__(cls,  #89 (line in Coconut source)
        mcTime: PTime,  #90 (line in Coconut source)
        mcInst: InstrumentName,  #91 (line in Coconut source)
        mcDur: DurT,  #92 (line in Coconut source)
        mcVol: Volume,  #93 (line in Coconut source)
        mcTranspose: AbsPitch=0):  #94 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (mcTime, mcInst, mcDur, mcVol, mcTranspose))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #89 (line in Coconut source)
        _field_defaults = {"mcTranspose": __new__.__defaults__[0]}  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mcTime', 'mcInst', 'mcDur', 'mcVol', 'mcTranspose'))  #89 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def merge(one: Performance, other: Performance) -> Performance:  #103 (line in Coconut source)
    """
    merge :: Performance -> Performance -> Performance
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(_merged)([one, other])  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #103 (line in Coconut source)


def _merged(performances: _coconut.typing.Sequence[Performance]) -> Performance:  #110 (line in Coconut source)
    """All of them at once (what's at the same time in two of them is first in the later one, as in Haskell)."""  #111 (line in Coconut source)
    return list(_heapq.merge(*reversed(performances), key=((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime"))))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #110 (line in Coconut source)


def metro(setting: int, d: Dur) -> DurT:  #115 (line in Coconut source)
    """
    metro :: Int -> Dur -> DurT
    -- how many seconds a whole note takes, if there are that many notes of
    --  some duration in a minute
    """  #120 (line in Coconut source)
    return Rational(60) / (setting * Rational(d))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metro)  #115 (line in Coconut source)


_start = MContext(Rational(0), AcousticGrandPiano, metro(120, qn), 127)  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def perform(music: Music[T.Any]) -> Performance:  #127 (line in Coconut source)
    """
    perform :: ToMusic1 a => Music a -> Performance
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(perform1)(toMusic1(music))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perform)  #127 (line in Coconut source)


def perform1(music: Music1) -> Performance:  #134 (line in Coconut source)
    """
    perform1 :: Music1 -> Performance
    """  #137 (line in Coconut source)
    return perform1Dur(music)[0]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perform1)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def perform1Dur(music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #141 (line in Coconut source)
    """
    perform1Dur :: Music1 -> (Performance, DurT)
    -- also how many seconds it takes
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(musicToMEvents)(_start, music)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perform1Dur)  #141 (line in Coconut source)


if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def musicToMEvents(ctx: MContext, music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #149 (line in Coconut source)
        """
    musicToMEvents :: MContext -> Music1 -> (Performance, DurT)
    """  #149 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #149 (line in Coconut source)
            if _coconut.isinstance(music, _coconut.unhandled_data_type(Seq, 2)[0] or Seq) or _coconut.isinstance(music, _coconut.unhandled_data_type(Par, 2)[0] or Par) or _coconut.isinstance(music, _coconut.unhandled_data_type(Modify, 2)[0] or Modify) or _coconut.isinstance(music, _coconut.unhandled_data_type(Forever, 1)[0] or Forever):  #149 (line in Coconut source)
                pass  #149 (line in Coconut source)
            elif _coconut.isinstance(music, _coconut.unhandled_data_type(Prim, 1)[0] or Prim):  #149 (line in Coconut source)
                _coconut.match_unhandled(music)  #149 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prim)(music))[0]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Note, 2)[0] or Note) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Rest, 1)[0] or Rest):  #149 (line in Coconut source)
                    pass  #149 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #149 (line in Coconut source)
            else:  #149 (line in Coconut source)
                _coconut.match_must_be_total(music)  #149 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Note, 'Note', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Rest, 'Rest', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Seq, 'Seq', 2)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Par, 'Par', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Modify, 'Modify', 2)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Forever, 'Forever', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        if _coconut.isinstance(music, Prim) and _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prim)(music))[0]  #154 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Note)  #154 (line in Coconut source)
            _coconut_case_d_0 = _coconut.data_fields_tuple(_coconut.fields_of(Note)(_coconut_case_item_0))[0]  #154 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Note)(_coconut_case_item_0))[1]  #154 (line in Coconut source)
            return ([noteToMEvent(ctx, _coconut_case_d_0, x),], _coconut_case_d_0 * ctx.mcDur)  #154 (line in Coconut source)
        if _coconut.isinstance(music, Prim) and _coconut.bool():  #155 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Prim)(music))[0]  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Rest)  #155 (line in Coconut source)
            _coconut_case_d_1 = _coconut.data_fields_tuple(_coconut.fields_of(Rest)(_coconut_case_item_1))[0]  #155 (line in Coconut source)
            return ([], _coconut_case_d_1 * ctx.mcDur)  #155 (line in Coconut source)
        if _coconut.isinstance(music, Seq):  #156 (line in Coconut source)
            _coconut_case_music_0 = _coconut_sentinel  #156 (line in Coconut source)
            _coconut_case_played_0 = [*scan(_coconut_partial(_and_then, ctx), _sequence_of(_coconut_case_music_0), ([], ctx.mcTime)),]  #157 (line in Coconut source)
            return (  #158 (line in Coconut source)
                [event for events, _ in _coconut_case_played_0 for event in events],  #159 (line in Coconut source)
                _coconut_case_played_0[-1][1] - ctx.mcTime)  #160 (line in Coconut source)
        if _coconut.isinstance(music, Par):  #162 (line in Coconut source)
            _coconut_case_music_1 = _coconut_sentinel  #162 (line in Coconut source)
            _coconut_case_played_1 = [musicToMEvents(ctx, m) for m in _parts_of(_coconut_case_music_1)]  #163 (line in Coconut source)
            return (_merged([events for events, _ in _coconut_case_played_1]), max((d for _, d in _coconut_case_played_1)))  #164 (line in Coconut source)
        if _coconut.isinstance(music, Modify):  #165 (line in Coconut source)
            control = _coconut_sentinel  #165 (line in Coconut source)
            _coconut_case_m_0 = _coconut.data_fields_tuple(_coconut.fields_of(Modify)(music))[1]  #165 (line in Coconut source)
            return _modified(ctx, control, _coconut_case_m_0)  #165 (line in Coconut source)
        if _coconut.isinstance(music, Forever):  #166 (line in Coconut source)
            raise ValueError(  #167 (line in Coconut source)
                "music that never ends can't be performed (cut can make it end)")  #168 (line in Coconut source)


        raise _coconut.NotImplementedError  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 ctx, music', {"ctx": 'MContext', "music": 'Music1', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #149 (line in Coconut source)
    def musicToMEvents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """
    musicToMEvents :: MContext -> Music1 -> (Performance, DurT)
    """  #149 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #149 (line in Coconut source)
        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Prim):  #154 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #154 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #154 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Note):  #154 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Note, 'Note', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #154 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_3[0]  #154 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[1]  #154 (line in Coconut source)
                                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                    _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #154 (line in Coconut source)
                d = _coconut_match_set_name_d  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return ([noteToMEvent(ctx, d, x),], d * ctx.mcDur)  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Prim):  #155 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Prim, 'Prim', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #155 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #155 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Rest):  #155 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Rest, 'Rest', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #155 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_7[0]  #155 (line in Coconut source)
                                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                    _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #155 (line in Coconut source)
                d = _coconut_match_set_name_d  #155 (line in Coconut source)

                return ([], d * ctx.mcDur)  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("music" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctx")  #156 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("music")  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Seq):  #156 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_8  #156 (line in Coconut source)
                    _coconut_match_set_name_music = _coconut_match_temp_9  #156 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Seq, 'Seq', 2)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #156 (line in Coconut source)
                music = _coconut_match_set_name_music  #156 (line in Coconut source)

                played = [*scan(_coconut_partial(_and_then, ctx), _sequence_of(music), ([], ctx.mcTime)),]  #157 (line in Coconut source)
                return ([event for events, _ in played for event in events],  #159 (line in Coconut source)
                    played[-1][1] - ctx.mcTime)  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("music" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ctx")  #162 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("music")  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Par):  #162 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_11  #162 (line in Coconut source)
                    _coconut_match_set_name_music = _coconut_match_temp_12  #162 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Par, 'Par', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #162 (line in Coconut source)
                music = _coconut_match_set_name_music  #162 (line in Coconut source)

                played = [musicToMEvents(ctx, m) for m in _parts_of(music)]  #163 (line in Coconut source)
                return (_merged([events for events, _ in played]), max((d for _, d in played)))  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Modify):  #165 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Modify, 'Modify', 2)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_control = _coconut_match_temp_15[0]  #165 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_15[1]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #165 (line in Coconut source)
                control = _coconut_match_set_name_control  #165 (line in Coconut source)
                m = _coconut_match_set_name_m  #165 (line in Coconut source)

                return _coconut_tail_call_of(_modified)(ctx, control, m)  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 2:  #166 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Forever):  #166 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Forever, 'Forever', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_match_check_0:  #166 (line in Coconut source)

                raise ValueError(  #167 (line in Coconut source)
                    "music that never ends can't be performed (cut can make it end)")  #168 (line in Coconut source)



        if _coconut_match_check_0 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def musicToMEvents', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




def _and_then(  #172 (line in Coconut source)
    ctx: MContext,  #173 (line in Coconut source)
    before: (_coconut.typing.Tuple[Performance, PTime]),  #174 (line in Coconut source)
    music: Music1) -> (  #175 (line in Coconut source)
    _coconut.typing.Tuple[Performance, PTime]):  #176 (line in Coconut source)
    """What's played after something that ended at some time, and when that ends."""  #177 (line in Coconut source)
    events, d = musicToMEvents(ctx._replace(mcTime=before[1]), music)  #178 (line in Coconut source)
    return (events, before[1] + d)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_and_then)  #172 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def _modified(ctx: MContext, control: Control, music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #182 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, OfTempo, 'OfTempo', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Transpose, 'Transpose', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Instrument, 'Instrument', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Phrase, 'Phrase', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        if _coconut.isinstance(control, OfTempo):  #184 (line in Coconut source)
            ratio = _coconut.data_fields_tuple(_coconut.fields_of(OfTempo)(control))[0]  #184 (line in Coconut source)
            _coconut_case_m_1 = music  #184 (line in Coconut source)
            return musicToMEvents(  #184 (line in Coconut source)
                ctx._replace(mcDur=ctx.mcDur / Rational(ratio)), _coconut_case_m_1)  #185 (line in Coconut source)
        if _coconut.isinstance(control, Transpose):  #187 (line in Coconut source)
            steps = _coconut.data_fields_tuple(_coconut.fields_of(Transpose)(control))[0]  #187 (line in Coconut source)
            _coconut_case_m_2 = music  #187 (line in Coconut source)
            return musicToMEvents(  #187 (line in Coconut source)
                ctx._replace(mcTranspose=ctx.mcTranspose + steps), _coconut_case_m_2)  #188 (line in Coconut source)
        if _coconut.isinstance(control, Instrument):  #190 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Instrument)(control))[0]  #190 (line in Coconut source)
            _coconut_case_m_3 = music  #190 (line in Coconut source)
            return musicToMEvents(ctx._replace(mcInst=name), _coconut_case_m_3)  #190 (line in Coconut source)
        if _coconut.isinstance(control, Phrase):  #191 (line in Coconut source)
            attributes = _coconut.data_fields_tuple(_coconut.fields_of(Phrase)(control))[0]  #191 (line in Coconut source)
            _coconut_case_m_4 = music  #191 (line in Coconut source)
            return phraseToMEvents(ctx, attributes, _coconut_case_m_4)  #191 (line in Coconut source)
        # (keys and custom controls don't change how it's played)
        _coconut_case_m_5 = music  #193 (line in Coconut source)
        return musicToMEvents(ctx, _coconut_case_m_5)  #193 (line in Coconut source)


else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('3 ctx, control, music', {"ctx": 'MContext', "control": 'Control', "music": 'Music1', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #182 (line in Coconut source)
    def _modified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #182 (line in Coconut source)
        if not _coconut_match_check_1:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #184 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #184 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, OfTempo):  #184 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, OfTempo, 'OfTempo', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_19  #184 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_ratio = _coconut_match_temp_20[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #184 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #184 (line in Coconut source)
                m = _coconut_match_set_name_m  #184 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(  #184 (line in Coconut source)
                    ctx._replace(mcDur=ctx.mcDur / Rational(ratio)), m)  #185 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #187 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Transpose):  #187 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Transpose, 'Transpose', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_22  #187 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_steps = _coconut_match_temp_23[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #187 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #187 (line in Coconut source)
                m = _coconut_match_set_name_m  #187 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(  #187 (line in Coconut source)
                    ctx._replace(mcTranspose=ctx.mcTranspose + steps), m)  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #190 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #190 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Instrument):  #190 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Instrument, 'Instrument', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_25  #190 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_26[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #190 (line in Coconut source)
                name = _coconut_match_set_name_name  #190 (line in Coconut source)
                m = _coconut_match_set_name_m  #190 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(ctx._replace(mcInst=name), m)  #190 (line in Coconut source)

        if not _coconut_match_check_1:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #191 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Phrase):  #191 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Phrase, 'Phrase', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_28  #191 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_29[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_1 = True  #191 (line in Coconut source)
            if _coconut_match_check_1:  #191 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #191 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #191 (line in Coconut source)
                m = _coconut_match_set_name_m  #191 (line in Coconut source)

                return _coconut_tail_call_of(phraseToMEvents)(ctx, attributes, m)  #191 (line in Coconut source)


        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #193 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_30  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #193 (line in Coconut source)
                m = _coconut_match_set_name_m  #193 (line in Coconut source)

                return _coconut_tail_call_of(musicToMEvents)(ctx, m)  #193 (line in Coconut source)



        if _coconut_match_check_1 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _modified', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _with_attribute(attribute: NoteAttribute, event: MEvent) -> MEvent:  #196 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, OfVolume, 'OfVolume', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Params, 'Params', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if _coconut.isinstance(attribute, OfVolume):  #198 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(OfVolume)(attribute))[0]  #198 (line in Coconut source)
            return event._replace(eVol=v)  #198 (line in Coconut source)
        if _coconut.isinstance(attribute, Params):  #199 (line in Coconut source)
            params = _coconut.data_fields_tuple(_coconut.fields_of(Params)(attribute))[0]  #199 (line in Coconut source)
            return event._replace(eParams=params)  #199 (line in Coconut source)
        return event  #200 (line in Coconut source)


else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('1 attribute, event', {"attribute": 'NoteAttribute', "event": 'MEvent', "return": 'MEvent'})  #196 (line in Coconut source)
    def _with_attribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_2:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, OfVolume):  #198 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, OfVolume, 'OfVolume', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_32  #198 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_33[0]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                v = _coconut_match_set_name_v  #198 (line in Coconut source)
                event = _coconut_match_set_name_event  #198 (line in Coconut source)

                return _coconut_tail_call_of(event._replace)(eVol=v)  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Params):  #199 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, Params, 'Params', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_35  #199 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_params = _coconut_match_temp_36[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                params = _coconut_match_set_name_params  #199 (line in Coconut source)
                event = _coconut_match_set_name_event  #199 (line in Coconut source)

                return _coconut_tail_call_of(event._replace)(eParams=params)  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("event" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("event")  #200 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_37  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                event = _coconut_match_set_name_event  #200 (line in Coconut source)

                return event  #200 (line in Coconut source)



        if _coconut_match_check_2 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_attribute', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




def noteToMEvent(ctx: MContext, d: Dur, x: Note1) -> MEvent:  #203 (line in Coconut source)
    """
    noteToMEvent :: MContext -> Dur -> (Pitch, [NoteAttribute]) -> MEvent
    """  #206 (line in Coconut source)
    p, attributes = x  #207 (line in Coconut source)
    event = MEvent(  #208 (line in Coconut source)
        ctx.mcTime, ctx.mcInst, absPitch(p) + ctx.mcTranspose, d * ctx.mcDur, ctx.mcVol)  #209 (line in Coconut source)
    return reduce(flip(_with_attribute), reversed(attributes), event)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noteToMEvent)  #203 (line in Coconut source)


_loudnesses: T.Dict[StdLoudness, int] = {  #214 (line in Coconut source)
    PPP: 40, PP: 50, P: 60, MP: 70, SF: 80, MF: 90, NF: 100, FF: 110, FFF: 120}  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)


def _stretched(played: (_coconut.typing.Tuple[Performance, DurT]), x: Dur) -> (_coconut.typing.Tuple[Performance, DurT]):  #219 (line in Coconut source)
    """Slower and slower, so that it takes that much more of its time."""  #220 (line in Coconut source)
    events, d = played  #221 (line in Coconut source)
    if not events or not d:  #222 (line in Coconut source)
        return played  #223 (line in Coconut source)
    start, ratio = events[0].eTime, Rational(x) / d  #224 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def later(event: MEvent) -> MEvent:  #226 (line in Coconut source)
        since = event.eTime - start  #227 (line in Coconut source)
        return _coconut_tail_call_of(event._replace)(  #228 (line in Coconut source)
            eTime=(1 + since * ratio) * since + start,  #229 (line in Coconut source)
            eDur=(1 + (2 * since + event.eDur) * ratio) * event.eDur)  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(later, None, lambda: {"MEvent": lambda: MEvent})  #226 (line in Coconut source)


    return ([later(event) for event in events], (1 + x) * d)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stretched)  #219 (line in Coconut source)


def _inflated(played: (_coconut.typing.Tuple[Performance, DurT]), x: Dur) -> (_coconut.typing.Tuple[Performance, DurT]):  #236 (line in Coconut source)
    """Louder and louder."""  #237 (line in Coconut source)
    events, d = played  #238 (line in Coconut source)
    if not events or not d:  #239 (line in Coconut source)
        return played  #240 (line in Coconut source)
    start, ratio = events[0].eTime, Rational(x) / d  #241 (line in Coconut source)
    return ([  #242 (line in Coconut source)
            e._replace(eVol=round((1 + (e.eTime - start) * ratio) * e.eVol))  #244 (line in Coconut source)
            for e in events],  #245 (line in Coconut source)
        d)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inflated)  #236 (line in Coconut source)


def _held(  #251 (line in Coconut source)
    played: (_coconut.typing.Tuple[Performance, DurT]),  #252 (line in Coconut source)
    x: Dur,  #253 (line in Coconut source)
    which: _coconut.typing.Callable[[MEvent], bool]=lambda _: True) -> (  #254 (line in Coconut source)
    _coconut.typing.Tuple[Performance, DurT]):  #255 (line in Coconut source)
    """With some notes that many times as long, without changing when the others start."""  #256 (line in Coconut source)
    return ([e._replace(eDur=x * e.eDur) if which(e) else e for e in played[0]], played[1])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_held)  #251 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def _with_phrase(attribute: PhraseAttribute, played: (_coconut.typing.Tuple[Performance, DurT])) -> (_coconut.typing.Tuple[Performance, DurT]):  #260 (line in Coconut source)
        """What an attribute does to what's played."""  #260 (line in Coconut source)

        _coconut_case_fields_14 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Accent, 'Accent', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Crescendo, 'Crescendo', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Diminuendo, 'Diminuendo', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Ritardando, 'Ritardando', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Accelerando, 'Accelerando', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Art, 'Art', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Staccato, 'Staccato', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Art, 'Art', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, Legato, 'Legato', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, Art, 'Art', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, Slurred, 'Slurred', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_item_2 = played  #263 (line in Coconut source)
        if _coconut.isinstance(attribute, Dyn) and _coconut.bool():  #263 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Dyn)(attribute))[0]  #263 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Accent)  #263 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #263 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #263 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Accent)(_coconut_case_item_3))[0]  #263 (line in Coconut source)
            events = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #263 (line in Coconut source)
            d = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #263 (line in Coconut source)
            return ([e._replace(eVol=round(_coconut_case_x_0 * e.eVol)) for e in events], d)  #264 (line in Coconut source)
        if _coconut.isinstance(attribute, Dyn) and _coconut.bool():  #266 (line in Coconut source)
            _coconut_case_played_2 = _coconut_sentinel  #266 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Dyn)(attribute))[0]  #266 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Crescendo)  #266 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Crescendo)(_coconut_case_item_4))[0]  #266 (line in Coconut source)
            return _inflated(_coconut_case_played_2, _coconut_case_x_1)  #266 (line in Coconut source)
        if _coconut.isinstance(attribute, Dyn) and _coconut.bool():  #267 (line in Coconut source)
            _coconut_case_played_3 = _coconut_sentinel  #267 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Dyn)(attribute))[0]  #267 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Diminuendo)  #267 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Diminuendo)(_coconut_case_item_5))[0]  #267 (line in Coconut source)
            return _inflated(_coconut_case_played_3, -_coconut_case_x_2)  #267 (line in Coconut source)
        if _coconut.isinstance(attribute, Tmp) and _coconut.bool():  #268 (line in Coconut source)
            _coconut_case_played_4 = _coconut_sentinel  #268 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(Tmp)(attribute))[0]  #268 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Ritardando)  #268 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Ritardando)(_coconut_case_item_6))[0]  #268 (line in Coconut source)
            return _stretched(_coconut_case_played_4, _coconut_case_x_3)  #268 (line in Coconut source)
        if _coconut.isinstance(attribute, Tmp) and _coconut.bool():  #269 (line in Coconut source)
            _coconut_case_played_5 = _coconut_sentinel  #269 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Tmp)(attribute))[0]  #269 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Accelerando)  #269 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Accelerando)(_coconut_case_item_7))[0]  #269 (line in Coconut source)
            return _stretched(_coconut_case_played_5, -_coconut_case_x_4)  #269 (line in Coconut source)
        if _coconut.isinstance(attribute, Art) and _coconut.bool():  #270 (line in Coconut source)
            _coconut_case_played_6 = _coconut_sentinel  #270 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(Art)(attribute))[0]  #270 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Staccato)  #270 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Staccato)(_coconut_case_item_8))[0]  #270 (line in Coconut source)
            return _held(_coconut_case_played_6, _coconut_case_x_5)  #270 (line in Coconut source)
        if _coconut.isinstance(attribute, Art) and _coconut.bool():  #271 (line in Coconut source)
            _coconut_case_played_7 = _coconut_sentinel  #271 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(Art)(attribute))[0]  #271 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Legato)  #271 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(Legato)(_coconut_case_item_9))[0]  #271 (line in Coconut source)
            return _held(_coconut_case_played_7, _coconut_case_x_6)  #271 (line in Coconut source)
        if _coconut.isinstance(attribute, Art) and _coconut.bool():  #272 (line in Coconut source)
            _coconut_case_played_8 = _coconut_sentinel  #272 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(Art)(attribute))[0]  #272 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Slurred)  #272 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(Slurred)(_coconut_case_item_10))[0]  #272 (line in Coconut source)
            last_start = max(map(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), _coconut_case_played_8[0]), default=0)  #273 (line in Coconut source)
            return _held(_coconut_case_played_8, _coconut_case_x_7, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), ((_coconut_complex_partial(_coconut.operator.lt, {1: last_start}, 2, ())), 0, False)))  #274 (line in Coconut source)
        # (ornaments and the other articulations aren't played)
        _coconut_case_played_9 = _coconut_sentinel  #276 (line in Coconut source)
        return _coconut_case_played_9  #276 (line in Coconut source)


else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('1 attribute, played', {"attribute": 'PhraseAttribute', "played": '(_coconut.typing.Tuple[Performance, DurT])', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #260 (line in Coconut source)
    def _with_phrase(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """What an attribute does to what's played."""  #260 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #260 (line in Coconut source)
        if not _coconut_match_check_3:  #263 (line in Coconut source)
            if _coconut_match_args_len == 2:  #263 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #263 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_38, Dyn)) and ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_39) == 2):  #263 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    _coconut_match_set_name_events = _coconut_match_temp_39[0]  #263 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_39[1]  #263 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #263 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_40[0]  #263 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_41, Accent):  #263 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, Accent, 'Accent', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                            if _coconut_match_temp_42 is not None:  #263 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_42[0]  #263 (line in Coconut source)
                                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                                    _coconut_match_check_3 = True  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)
                x = _coconut_match_set_name_x  #263 (line in Coconut source)
                events = _coconut_match_set_name_events  #263 (line in Coconut source)
                d = _coconut_match_set_name_d  #263 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #263 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Dyn(Accent(x)), (events, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #263 (line in Coconut source)

                return ([e._replace(eVol=round(x * e.eVol)) for e in events], d)  #264 (line in Coconut source)

        if not _coconut_match_check_3:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Dyn):  #266 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_44  #266 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #266 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_temp_45[0]  #266 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_46, Crescendo):  #266 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, Crescendo, 'Crescendo', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                            if _coconut_match_temp_47 is not None:  #266 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_47[0]  #266 (line in Coconut source)
                                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                                    _coconut_match_check_3 = True  #266 (line in Coconut source)
            if _coconut_match_check_3:  #266 (line in Coconut source)
                x = _coconut_match_set_name_x  #266 (line in Coconut source)
                played = _coconut_match_set_name_played  #266 (line in Coconut source)

                return _coconut_tail_call_of(_inflated)(played, x)  #266 (line in Coconut source)

        if not _coconut_match_check_3:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #267 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #267 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, Dyn):  #267 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_49  #267 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #267 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50[0]  #267 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_51, Diminuendo):  #267 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, Diminuendo, 'Diminuendo', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                            if _coconut_match_temp_52 is not None:  #267 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_52[0]  #267 (line in Coconut source)
                                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                                    _coconut_match_check_3 = True  #267 (line in Coconut source)
            if _coconut_match_check_3:  #267 (line in Coconut source)
                x = _coconut_match_set_name_x  #267 (line in Coconut source)
                played = _coconut_match_set_name_played  #267 (line in Coconut source)

                return _coconut_tail_call_of(_inflated)(played, -x)  #267 (line in Coconut source)

        if not _coconut_match_check_3:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Tmp):  #268 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_54  #268 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #268 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #268 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, Ritardando):  #268 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Ritardando, 'Ritardando', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #268 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_57[0]  #268 (line in Coconut source)
                                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                                    _coconut_match_check_3 = True  #268 (line in Coconut source)
            if _coconut_match_check_3:  #268 (line in Coconut source)
                x = _coconut_match_set_name_x  #268 (line in Coconut source)
                played = _coconut_match_set_name_played  #268 (line in Coconut source)

                return _coconut_tail_call_of(_stretched)(played, x)  #268 (line in Coconut source)

        if not _coconut_match_check_3:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Tmp):  #269 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_58, Tmp, 'Tmp', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_59  #269 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #269 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60[0]  #269 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_61, Accelerando):  #269 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Accelerando, 'Accelerando', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                            if _coconut_match_temp_62 is not None:  #269 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_62[0]  #269 (line in Coconut source)
                                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                                    _coconut_match_check_3 = True  #269 (line in Coconut source)
            if _coconut_match_check_3:  #269 (line in Coconut source)
                x = _coconut_match_set_name_x  #269 (line in Coconut source)
                played = _coconut_match_set_name_played  #269 (line in Coconut source)

                return _coconut_tail_call_of(_stretched)(played, -x)  #269 (line in Coconut source)

        if not _coconut_match_check_3:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Art):  #270 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, Art, 'Art', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    _coconut_match_set_name_played = _coconut_match_temp_64  #270 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #270 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_temp_65[0]  #270 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_66, Staccato):  #270 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, Staccato, 'Staccato', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                            if _coconut_match_temp_67 is not None:  #270 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_67[0]  #270 (line in Coconut source)
                                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                                    _coconut_match_check_3 = True  #270 (line in Coconut source)
            if _coconut_match_check_3:  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)
                played = _coconut_match_set_name_played  #270 (line in Coconut source)

                return _coconut_tail_call_of(_held)(played, x)  #270 (line in Coconut source)

        if not _coconut_match_check_3:  #271 (line in Coconut source)
            if not TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Art)) if 1 <= _coconut_match_args_len <= 2 else False  #271 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #271 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[0]  #271 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #271 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Art):  #271 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_68, Art, 'Art', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                        _coconut_match_set_name_played = _coconut_match_temp_69  #271 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #271 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut_match_temp_70[0]  #271 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_71, Legato):  #271 (line in Coconut source)
                                _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_71, Legato, 'Legato', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                                if _coconut_match_temp_72 is not None:  #271 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_72[0]  #271 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                                        _coconut_match_check_3 = True  #271 (line in Coconut source)
                if _coconut_match_check_3:  #271 (line in Coconut source)
                    x = _coconut_match_set_name_x  #271 (line in Coconut source)
                    played = _coconut_match_set_name_played  #271 (line in Coconut source)

                    return _coconut_tail_call_of(_held)(played, x)  #271 (line in Coconut source)

        if not _coconut_match_check_3:  #272 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #272 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #272 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #272 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Art):  #272 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Art, 'Art', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                        _coconut_match_set_name_played = _coconut_match_temp_74  #272 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #272 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut_match_temp_75[0]  #272 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_76, Slurred):  #272 (line in Coconut source)
                                _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, Slurred, 'Slurred', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                                if _coconut_match_temp_77 is not None:  #272 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_77[0]  #272 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                                        _coconut_match_check_3 = True  #272 (line in Coconut source)
                if _coconut_match_check_3:  #272 (line in Coconut source)
                    x = _coconut_match_set_name_x  #272 (line in Coconut source)
                    played = _coconut_match_set_name_played  #272 (line in Coconut source)

                    last_start = max(map(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), played[0]), default=0)  #273 (line in Coconut source)
                    return _coconut_tail_call_of(_held)(played, x, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.eTime) if TYPE_CHECKING else _coconut.operator.attrgetter("eTime")), ((_coconut_complex_partial(_coconut.operator.lt, {1: last_start}, 2, ())), 0, False)))  #274 (line in Coconut source)


        if not _coconut_match_check_3:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("played" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("played")  #276 (line in Coconut source)
                _coconut_match_set_name_played = _coconut_match_temp_78  #276 (line in Coconut source)
                if not _coconut_match_kwargs:  #276 (line in Coconut source)
                    _coconut_match_check_3 = True  #276 (line in Coconut source)
            if _coconut_match_check_3:  #276 (line in Coconut source)
                played = _coconut_match_set_name_played  #276 (line in Coconut source)

                return played  #276 (line in Coconut source)



        if _coconut_match_check_3 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_phrase', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




if TYPE_CHECKING:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    def phraseToMEvents(ctx: MContext, attributes: _coconut.typing.Sequence[PhraseAttribute], music: Music1) -> (_coconut.typing.Tuple[Performance, DurT]):  #279 (line in Coconut source)
        """
    phraseToMEvents :: MContext -> [PhraseAttribute] -> Music1 -> (Performance, DurT)
    """  #279 (line in Coconut source)

        _coconut_case_fields_30 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, OfStdLoudness, 'OfStdLoudness', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, Loudness, 'Loudness', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) == 0:  #288 (line in Coconut source)
            _coconut_case_m_6 = music  #288 (line in Coconut source)
            return musicToMEvents(ctx, _coconut_case_m_6)  #288 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) >= 1 and _coconut.bool():  #289 (line in Coconut source)
            _coconut_case_item_11 = attributes[0]  # pyright: ignore[reportGeneralTypeIssues]  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, Dyn)  #289 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(Dyn)(_coconut_case_item_11))[0]  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, OfStdLoudness)  #289 (line in Coconut source)
            loudness = _coconut.data_fields_tuple(_coconut.fields_of(OfStdLoudness)(_coconut_case_item_12))[0]  #289 (line in Coconut source)
            _coconut_case_others_0 = _coconut.list(attributes)[1:]  #289 (line in Coconut source)
            _coconut_case_m_7 = music  #289 (line in Coconut source)
            return phraseToMEvents(ctx._replace(mcVol=_loudnesses[loudness]), _coconut_case_others_0, _coconut_case_m_7)  #290 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) >= 1 and _coconut.bool():  #291 (line in Coconut source)
            _coconut_case_item_13 = attributes[0]  # pyright: ignore[reportGeneralTypeIssues]  #291 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, Dyn)  #291 (line in Coconut source)
            _coconut_case_item_14 = _coconut.data_fields_tuple(_coconut.fields_of(Dyn)(_coconut_case_item_13))[0]  #291 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, Loudness)  #291 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Loudness)(_coconut_case_item_14))[0]  #291 (line in Coconut source)
            _coconut_case_others_1 = _coconut.list(attributes)[1:]  #291 (line in Coconut source)
            _coconut_case_m_8 = music  #291 (line in Coconut source)
            return phraseToMEvents(  #291 (line in Coconut source)
                ctx._replace(mcVol=round(x)), _coconut_case_others_1, _coconut_case_m_8)  #292 (line in Coconut source)
        if _coconut.isinstance(attributes, _coconut.abc.Sequence) and not _coconut.isinstance(attributes, (_coconut.str, _coconut.bytes)) and _coconut.len(attributes) >= 1:  #294 (line in Coconut source)
            attribute = _coconut_sentinel  #294 (line in Coconut source)
            _coconut_case_others_2 = _coconut.list(attributes)[1:]  #294 (line in Coconut source)
            _coconut_case_m_9 = music  #294 (line in Coconut source)
            return _with_phrase(  #294 (line in Coconut source)
                attribute, phraseToMEvents(ctx, _coconut_case_others_2, _coconut_case_m_9))  #295 (line in Coconut source)


        raise _coconut.NotImplementedError  #279 (line in Coconut source)
else:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    @_coconut_match_params('3 ctx, attributes, music', {"ctx": 'MContext', "attributes": '_coconut.typing.Sequence[PhraseAttribute]', "music": 'Music1', "return": '(_coconut.typing.Tuple[Performance, DurT])'})  #279 (line in Coconut source)
    def phraseToMEvents(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)
        """
    phraseToMEvents :: MContext -> [PhraseAttribute] -> Music1 -> (Performance, DurT)
    """  #279 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #279 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #279 (line in Coconut source)
        while True:  #279 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #279 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #279 (line in Coconut source)
            if not _coconut_match_check_4:  #288 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_args[0]  #288 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[1]  #288 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #288 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list) or _coconut.isinstance(_coconut_match_temp_79, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_79) == 0):  #288 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_80  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_4 = True  #288 (line in Coconut source)
                if _coconut_match_check_4:  #288 (line in Coconut source)
                    ctx = _coconut_match_set_name_ctx  #288 (line in Coconut source)
                    m = _coconut_match_set_name_m  #288 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_79, _coconut.str_like_types)):  #288 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ctx, [], m)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #288 (line in Coconut source)

                    return _coconut_tail_call_of(musicToMEvents)(ctx, m)  #288 (line in Coconut source)

            if not _coconut_match_check_4:  #289 (line in Coconut source)
                if not TYPE_CHECKING:  #289 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #289 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #289 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #289 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_args[1]  #289 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #289 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list) or _coconut.isinstance(_coconut_match_temp_81, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_81) >= 1):  #289 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut_match_temp_81[0]  #289 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_82  #289 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_83, Dyn):  #289 (line in Coconut source)
                                _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                                _coconut_match_temp_85 = _coconut.list(_coconut_match_temp_81)[1:]  #289 (line in Coconut source)
                                if _coconut_match_temp_84 is not None:  #289 (line in Coconut source)
                                    _coconut_match_temp_86 = _coconut_match_temp_84[0]  #289 (line in Coconut source)
                                    _coconut_match_set_name_others = _coconut_match_temp_85  #289 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_86, OfStdLoudness):  #289 (line in Coconut source)
                                        _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_86, OfStdLoudness, 'OfStdLoudness', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                                        if _coconut_match_temp_87 is not None:  #289 (line in Coconut source)
                                            _coconut_match_set_name_loudness = _coconut_match_temp_87[0]  #289 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                                _coconut_match_check_4 = True  #289 (line in Coconut source)
                    if _coconut_match_check_4:  #289 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #289 (line in Coconut source)
                        loudness = _coconut_match_set_name_loudness  #289 (line in Coconut source)
                        others = _coconut_match_set_name_others  #289 (line in Coconut source)
                        m = _coconut_match_set_name_m  #289 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_81, _coconut.str_like_types)):  #289 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ctx, [Dyn(OfStdLoudness(loudness))] + others, m)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)

                        try:  #290 (line in Coconut source)
                            _coconut_tre_check_0 = phraseToMEvents is _coconut_recursive_func_0  #290 (line in Coconut source)
                        except _coconut.NameError:  #290 (line in Coconut source)
                            _coconut_tre_check_0 = False  #290 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #290 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(ctx._replace(mcVol=_loudnesses[loudness]), others, m)  #290 (line in Coconut source)
                            continue  #290 (line in Coconut source)
                        else:  #290 (line in Coconut source)
                            return _coconut_tail_call_of(phraseToMEvents)(ctx._replace(mcVol=_loudnesses[loudness]), others, m)  #290 (line in Coconut source)


            if not _coconut_match_check_4:  #291 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #291 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #291 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_match_args[1]  #291 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #291 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list) or _coconut.isinstance(_coconut_match_temp_88, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_88) >= 1):  #291 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut_match_temp_88[0]  #291 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_89  #291 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_90, Dyn):  #291 (line in Coconut source)
                                _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, Dyn, 'Dyn', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                                _coconut_match_temp_92 = _coconut.list(_coconut_match_temp_88)[1:]  #291 (line in Coconut source)
                                if _coconut_match_temp_91 is not None:  #291 (line in Coconut source)
                                    _coconut_match_temp_93 = _coconut_match_temp_91[0]  #291 (line in Coconut source)
                                    _coconut_match_set_name_others = _coconut_match_temp_92  #291 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_93, Loudness):  #291 (line in Coconut source)
                                        _coconut_match_temp_94 = _coconut_match_fields(_coconut_match_temp_93, Loudness, 'Loudness', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                                        if _coconut_match_temp_94 is not None:  #291 (line in Coconut source)
                                            _coconut_match_set_name_x = _coconut_match_temp_94[0]  #291 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #291 (line in Coconut source)
                                                _coconut_match_check_4 = True  #291 (line in Coconut source)
                    if _coconut_match_check_4:  #291 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #291 (line in Coconut source)
                        x = _coconut_match_set_name_x  #291 (line in Coconut source)
                        others = _coconut_match_set_name_others  #291 (line in Coconut source)
                        m = _coconut_match_set_name_m  #291 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_88, _coconut.str_like_types)):  #291 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ctx, [Dyn(Loudness(x))] + others, m)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #291 (line in Coconut source)

                        try:  #291 (line in Coconut source)
                            _coconut_tre_check_0 = phraseToMEvents is _coconut_recursive_func_0  #291 (line in Coconut source)
                        except _coconut.NameError:  #291 (line in Coconut source)
                            _coconut_tre_check_0 = False  #291 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #291 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #291 (line in Coconut source)
                                ctx._replace(mcVol=round(x)), others, m)  #292 (line in Coconut source)
                            continue  #291 (line in Coconut source)
                        else:  #291 (line in Coconut source)
                            return _coconut_tail_call_of(phraseToMEvents)(  #291 (line in Coconut source)
                                ctx._replace(mcVol=round(x)), others, m)  #292 (line in Coconut source)


            if not _coconut_match_check_4:  #294 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #294 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #294 (line in Coconut source)
                    if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("ctx" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("m" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                        _coconut_match_set_name_ctx = _coconut_match_args[0]  #294 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_match_args[1]  #294 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #294 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list) or _coconut.isinstance(_coconut_match_temp_95, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_95) >= 1):  #294 (line in Coconut source)
                            _coconut_match_set_name_attribute = _coconut_match_temp_95[0]  #294 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_96  #294 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut.list(_coconut_match_temp_95)[1:]  #294 (line in Coconut source)
                            _coconut_match_set_name_others = _coconut_match_temp_97  #294 (line in Coconut source)
                            if not _coconut_match_kwargs:  #294 (line in Coconut source)
                                _coconut_match_check_4 = True  #294 (line in Coconut source)
                    if _coconut_match_check_4:  #294 (line in Coconut source)
                        ctx = _coconut_match_set_name_ctx  #294 (line in Coconut source)
                        attribute = _coconut_match_set_name_attribute  #294 (line in Coconut source)
                        others = _coconut_match_set_name_others  #294 (line in Coconut source)
                        m = _coconut_match_set_name_m  #294 (line in Coconut source)
                        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_95, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_95, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_95, _coconut.str_like_types)):  #294 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ctx, [attribute] + others, m)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #294 (line in Coconut source)

                        return _coconut_tail_call_of(_with_phrase)(  #294 (line in Coconut source)
                            attribute, phraseToMEvents(ctx, others, m))  #295 (line in Coconut source)



            if _coconut_match_check_4 is False:  #279 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def phraseToMEvents', _coconut_match_args, _coconut_match_kwargs)  #279 (line in Coconut source)
            return None  #279 (line in Coconut source)

    _coconut_recursive_func_0 = phraseToMEvents  #279 (line in Coconut source)



__all__ = [  #299 (line in Coconut source)
    "PTime",  #300 (line in Coconut source)
    "DurT",  #301 (line in Coconut source)
    "MEvent",  #302 (line in Coconut source)
    "Performance",  #303 (line in Coconut source)
    "MContext",  #304 (line in Coconut source)
    "merge",  #305 (line in Coconut source)
    "metro",  #306 (line in Coconut source)
    "perform",  #307 (line in Coconut source)
    "perform1",  #308 (line in Coconut source)
    "perform1Dur",  #309 (line in Coconut source)
    "musicToMEvents",  #310 (line in Coconut source)
    "noteToMEvent",  #311 (line in Coconut source)
    "phraseToMEvents"]  #312 (line in Coconut source)
