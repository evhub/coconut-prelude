#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4c60a03

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Control/Debounce.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Debounce (from the auto-update package): an action that runs at most
once in a while, however often it's asked for.

    @do
    async def main() -> IO[Unit]:
        save = await mkDebounce(DebounceSettings(saveToDisk, debounceFreq=500000))
        return forever(edit `seqM` save)

It runs in a thread of its own, and exceptions that it throws are ignored.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import time as _time  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import seqM  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #20 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #20 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #21 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryTakeMVar  #21 (line in Coconut source)
from prelude.Control.Exception import catch  #29 (line in Coconut source)
from prelude.Control.Exception import mask_  #29 (line in Coconut source)
from prelude.Control.Monad import void  #30 (line in Coconut source)
from prelude.GHC.Conc import labelThread  #31 (line in Coconut source)
from prelude.Data.IORef import IORef  #32 (line in Coconut source)
from prelude.Data.IORef import newIORef  #32 (line in Coconut source)
from prelude.Data.IORef import readIORef  #32 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #32 (line in Coconut source)


class _coconut_union_DebounceEdge(_coconut.union_base):  #35 (line in Coconut source)
    """
    data DebounceEdge
    """  #38 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Leading], _coconut.typing.Type[LeadingMute], _coconut.typing.Type[Trailing], _coconut.typing.Type[TrailingDelay]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DebounceEdge]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('Leading', 'LeadingMute', 'Trailing', 'TrailingDelay')  #35 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DebounceEdge = _coconut.class_named(_coconut_py_str('DebounceEdge'))(_coconut_union_DebounceEdge)  #35 (line in Coconut source)
class Leading(_coconut_union_DebounceEdge, _coconut.collections.namedtuple("Leading", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class LeadingMute(_coconut_union_DebounceEdge, _coconut.collections.namedtuple("LeadingMute", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Trailing(_coconut_union_DebounceEdge, _coconut.collections.namedtuple("Trailing", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class TrailingDelay(_coconut_union_DebounceEdge, _coconut.collections.namedtuple("TrailingDelay", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)



#: leadingEdge :: DebounceEdge
#: -- run it at once, and again after a while if it has been asked for since
if TYPE_CHECKING:  #35 (line in Coconut source)
    DebounceEdge = Leading | LeadingMute | Trailing | TrailingDelay  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_DebounceEdge.__union_variants__ = (Leading, LeadingMute, Trailing, TrailingDelay)  #35 (line in Coconut source)
    _coconut_union_DebounceEdge.__union__ = _coconut_union_DebounceEdge  #35 (line in Coconut source)
    DebounceEdge = _coconut_union_DebounceEdge  #35 (line in Coconut source)

leadingEdge = Leading()  #47 (line in Coconut source)

#: leadingMuteEdge :: DebounceEdge
#: -- run it at once, and ignore what's asked for during the time after that
leadingMuteEdge = LeadingMute()  #51 (line in Coconut source)

#: trailingEdge :: DebounceEdge
#: -- run it a while after it's first asked for
trailingEdge = Trailing()  #55 (line in Coconut source)

#: trailingDelayEdge :: DebounceEdge
#: -- run it once it hasn't been asked for in a while
trailingDelayEdge = TrailingDelay()  #59 (line in Coconut source)


class DebounceSettings(_coconut.NamedTuple("DebounceSettings", [("debounceAction", 'IO[T.Any]'), ("debounceFreq", 'int'), ("debounceEdge", 'DebounceEdge'), ("debounceThreadName", 'str')])):  #62 (line in Coconut source)
    """
    data DebounceSettings = DebounceSettings
        { debounceFreq :: Int  -- microseconds between runs
        , debounceAction :: IO ()
        , debounceEdge :: DebounceEdge
        , debounceThreadName :: String
        }
    """  #75 (line in Coconut source)


    #: defaultDebounceSettings :: DebounceSettings
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('debounceAction', 'debounceFreq', 'debounceEdge', 'debounceThreadName')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        debounceAction: IO[T.Any]  #62 (line in Coconut source)
        debounceFreq: int  #62 (line in Coconut source)
        debounceEdge: DebounceEdge  #62 (line in Coconut source)
        debounceThreadName: str  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (debounceAction, debounceFreq, debounceEdge, debounceThreadName,) = _coconut.data_field_getters(4)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    def __new__(cls,  #62 (line in Coconut source)
        debounceAction: IO[T.Any],  #63 (line in Coconut source)
        debounceFreq: int=1000000,  #64 (line in Coconut source)
        debounceEdge: DebounceEdge=leadingEdge,  #65 (line in Coconut source)
        debounceThreadName: str="Debounce"):  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (debounceAction, debounceFreq, debounceEdge, debounceThreadName))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #62 (line in Coconut source)
        _field_defaults = {"debounceFreq": __new__.__defaults__[0], "debounceEdge": __new__.__defaults__[1], "debounceThreadName": __new__.__defaults__[2]}  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('debounceAction', 'debounceFreq', 'debounceEdge', 'debounceThreadName'))  #62 (line in Coconut source)

defaultDebounceSettings = DebounceSettings(IO.__pure__(()))  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def mkDebounce(settings: DebounceSettings) -> IO[IO[Unit]]:  #82 (line in Coconut source)
    """
    mkDebounce :: DebounceSettings -> IO (IO ())
    """  #85 (line in Coconut source)
    # (whoever takes the baton starts the thread, which gives it back when it's done)
    return _coconut_tail_call_of((bind))(newMVar(()), _coconut_partial(_debounce,  #87 (line in Coconut source)
        settings.debounceEdge,  #88 (line in Coconut source)
        _quietly(settings.debounceAction),  #89 (line in Coconut source)
        settings.debounceFreq,  #90 (line in Coconut source)
        _coconut_partial(_forked, settings.debounceThreadName)))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkDebounce)  #82 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _quietly(action: IO[T.Any]) -> IO[Unit]:  #95 (line in Coconut source)
    return _coconut_tail_call_of(catch)(void(action), lambda _: IO.__pure__(()))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quietly)  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _forked(name: str, action: IO[T.Any]) -> IO[Unit]:  #98 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mask_(forkIO(action)), _coconut_complex_partial(labelThread, {1: name}, 2, ()))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forked)  #98 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _with_baton(baton: MVar[Unit], start: IO[Unit], otherwise: IO[Unit]) -> IO[Unit]:  #103 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryTakeMVar(baton), (lambda taken: start if (isinstance)(taken, Just) else otherwise))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_baton)  #103 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    _Fork = _coconut.TypeAliasType("_Fork", '_coconut.typing.Callable[[IO[T.Any]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    _Fork = _coconut_type_alias('_Fork', '_coconut.typing.Callable[[IO[T.Any]], IO[Unit]]', _coconut.globals())  #107 (line in Coconut source)



if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _debounce(edge: DebounceEdge, action: IO[Unit], freq: int, fork: _Fork, baton: MVar[Unit]) -> IO[IO[Unit]]:  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(edge, Leading) or _coconut.isinstance(edge, LeadingMute) or _coconut.isinstance(edge, Trailing) or _coconut.isinstance(edge, TrailingDelay):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(edge)  #110 (line in Coconut source)
        if _coconut.isinstance(edge, Leading):  #118 (line in Coconut source)
            return fmap(  #118 (line in Coconut source)
                _coconut_partial(_leading, action, freq, fork, baton), newEmptyMVar)  #119 (line in Coconut source)
        if _coconut.isinstance(edge, LeadingMute):  #121 (line in Coconut source)
            return IO.__pure__(_with_baton(  #121 (line in Coconut source)
                baton,  #122 (line in Coconut source)
                fork((seqM)((seqM)(action, threadDelay(freq)), putMVar(baton, ()))),  #123 (line in Coconut source)
                IO.__pure__(())))  #124 (line in Coconut source)
        if _coconut.isinstance(edge, Trailing):  #126 (line in Coconut source)
            return IO.__pure__(_with_baton(  #126 (line in Coconut source)
                baton,  #127 (line in Coconut source)
                fork((seqM)((seqM)(threadDelay(freq), action), putMVar(baton, ()))),  #128 (line in Coconut source)
                IO.__pure__(())))  #129 (line in Coconut source)
        if _coconut.isinstance(edge, TrailingDelay):  #131 (line in Coconut source)
            return fmap(_coconut_partial(_trailing_delay, action, freq, fork, baton), newIORef(0.0))  #132 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('1 edge, action, freq, fork, baton', {"edge": 'DebounceEdge', "action": 'IO[Unit]', "freq": 'int', "fork": '_Fork', "baton": 'MVar[Unit]', "return": 'IO[IO[Unit]]'})  #110 (line in Coconut source)
    def _debounce(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("freq" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("fork" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("baton" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #118 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #118 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("freq")  #118 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fork")  #118 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("baton")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leading):  #118 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Leading and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Leading, 'Leading', 0)  #118 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_1  #118 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_match_temp_2  #118 (line in Coconut source)
                    _coconut_match_set_name_fork = _coconut_match_temp_3  #118 (line in Coconut source)
                    _coconut_match_set_name_baton = _coconut_match_temp_4  #118 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                action = _coconut_match_set_name_action  #118 (line in Coconut source)
                freq = _coconut_match_set_name_freq  #118 (line in Coconut source)
                fork = _coconut_match_set_name_fork  #118 (line in Coconut source)
                baton = _coconut_match_set_name_baton  #118 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(  #118 (line in Coconut source)
                    _leading, action, freq, fork, baton), newEmptyMVar)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("freq" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("fork" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("baton" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #121 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("freq")  #121 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fork")  #121 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("baton")  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LeadingMute):  #121 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is LeadingMute and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, LeadingMute, 'LeadingMute', 0)  #121 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_7  #121 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_match_temp_8  #121 (line in Coconut source)
                    _coconut_match_set_name_fork = _coconut_match_temp_9  #121 (line in Coconut source)
                    _coconut_match_set_name_baton = _coconut_match_temp_10  #121 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                action = _coconut_match_set_name_action  #121 (line in Coconut source)
                freq = _coconut_match_set_name_freq  #121 (line in Coconut source)
                fork = _coconut_match_set_name_fork  #121 (line in Coconut source)
                baton = _coconut_match_set_name_baton  #121 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_with_baton(  #121 (line in Coconut source)
                    baton,  #122 (line in Coconut source)
                    fork((seqM)((seqM)(action, threadDelay(freq)), putMVar(baton, ()))),  #123 (line in Coconut source)
                    IO.__pure__(())))  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("freq" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("fork" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("baton" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #126 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("freq")  #126 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fork")  #126 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("baton")  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Trailing):  #126 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Trailing and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Trailing, 'Trailing', 0)  #126 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_13  #126 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_match_temp_14  #126 (line in Coconut source)
                    _coconut_match_set_name_fork = _coconut_match_temp_15  #126 (line in Coconut source)
                    _coconut_match_set_name_baton = _coconut_match_temp_16  #126 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                action = _coconut_match_set_name_action  #126 (line in Coconut source)
                freq = _coconut_match_set_name_freq  #126 (line in Coconut source)
                fork = _coconut_match_set_name_fork  #126 (line in Coconut source)
                baton = _coconut_match_set_name_baton  #126 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(_with_baton(  #126 (line in Coconut source)
                    baton,  #127 (line in Coconut source)
                    fork((seqM)((seqM)(threadDelay(freq), action), putMVar(baton, ()))),  #128 (line in Coconut source)
                    IO.__pure__(())))  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("freq" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("fork" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("baton" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #131 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("freq")  #131 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("fork")  #131 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("baton")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, TrailingDelay):  #131 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is TrailingDelay and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, TrailingDelay, 'TrailingDelay', 0)  #131 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_19  #131 (line in Coconut source)
                    _coconut_match_set_name_freq = _coconut_match_temp_20  #131 (line in Coconut source)
                    _coconut_match_set_name_fork = _coconut_match_temp_21  #131 (line in Coconut source)
                    _coconut_match_set_name_baton = _coconut_match_temp_22  #131 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                action = _coconut_match_set_name_action  #131 (line in Coconut source)
                freq = _coconut_match_set_name_freq  #131 (line in Coconut source)
                fork = _coconut_match_set_name_fork  #131 (line in Coconut source)
                baton = _coconut_match_set_name_baton  #131 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_partial(_trailing_delay, action, freq, fork, baton), newIORef(0.0))  #132 (line in Coconut source)



        if _coconut_match_check_0 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _debounce', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




@_coconut_tco  #135 (line in Coconut source)
def _leading(  #135 (line in Coconut source)
    action: IO[Unit],  #136 (line in Coconut source)
    freq: int,  #137 (line in Coconut source)
    fork: _Fork,  #138 (line in Coconut source)
    baton: MVar[Unit],  #139 (line in Coconut source)
    trigger: MVar[Unit]  #140 (line in Coconut source)
    ) -> IO[Unit]:  #141 (line in Coconut source)
    @do  #142 (line in Coconut source)
    async def running() -> IO[Unit]:  #143 (line in Coconut source)
        await action  #144 (line in Coconut source)
        await threadDelay(freq)  #145 (line in Coconut source)
        asked = await tryTakeMVar(trigger)  #146 (line in Coconut source)
        return running() if (isinstance)(asked, Just) else putMVar(baton, ())  #147 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(running, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #142 (line in Coconut source)


    return _coconut_tail_call_of(_with_baton)(  #149 (line in Coconut source)
        baton, (seqM)(tryTakeMVar(trigger), fork(running())), void(tryPutMVar(trigger, ())))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leading)  #135 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _trailing_delay(  #154 (line in Coconut source)
    action: IO[Unit],  #155 (line in Coconut source)
    freq: int,  #156 (line in Coconut source)
    fork: _Fork,  #157 (line in Coconut source)
    baton: MVar[Unit],  #158 (line in Coconut source)
    asked: IORef[float]  #159 (line in Coconut source)
    ) -> IO[Unit]:  #160 (line in Coconut source)
    def left(now: float, since: float) -> int:  #161 (line in Coconut source)
        return freq - int((now - since) * 1000000)  #161 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(left, None, lambda: {"float": lambda: float, "int": lambda: int})  #161 (line in Coconut source)


    @do  #163 (line in Coconut source)
    async def waiting(delay: int) -> IO[Unit]:  #164 (line in Coconut source)
        await threadDelay(delay)  #165 (line in Coconut source)
        now = await _now  #166 (line in Coconut source)
        still = left(now, await readIORef(asked))  #167 (line in Coconut source)
        if still > 0:  #168 (line in Coconut source)
            return waiting(still)  #169 (line in Coconut source)
        await action  #170 (line in Coconut source)
        again = await readIORef(asked)  #171 (line in Coconut source)
        return (  #172 (line in Coconut source)
            waiting(max(1, left(await _now, again)))  #173 (line in Coconut source)
            if again > now  #174 (line in Coconut source)
            else putMVar(baton, ()))  #175 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(waiting, None, lambda: {"int": lambda: int, "IO": lambda: IO, "Unit": lambda: Unit})  #163 (line in Coconut source)


    return _coconut_tail_call_of((seqM))(  #178 (line in Coconut source)
        (bind)(_now, _coconut_partial(writeIORef, asked)),  #180 (line in Coconut source)
        _with_baton(baton, fork(waiting(freq)), IO.__pure__(())))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trailing_delay)  #154 (line in Coconut source)


_now: IO[float] = IO(_time.monotonic)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)


__all__ = [  #188 (line in Coconut source)
    "DebounceEdge",  #189 (line in Coconut source)
    "leadingEdge",  #190 (line in Coconut source)
    "leadingMuteEdge",  #191 (line in Coconut source)
    "trailingEdge",  #192 (line in Coconut source)
    "trailingDelayEdge",  #193 (line in Coconut source)
    "DebounceSettings",  #194 (line in Coconut source)
    "defaultDebounceSettings",  #195 (line in Coconut source)
    "mkDebounce",  #196 (line in Coconut source)
    "Leading",  #197 (line in Coconut source)
    "LeadingMute",  #198 (line in Coconut source)
    "Trailing",  #199 (line in Coconut source)
    "TrailingDelay"]  #200 (line in Coconut source)
