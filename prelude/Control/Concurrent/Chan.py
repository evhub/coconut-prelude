#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54775179

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Concurrent/Chan.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Chan: unbounded FIFO channels between threads.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Unit  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.foldable import mapM_  #10 (line in Coconut source)
from prelude.Control.Exception import mask_  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVar  #12 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields__Item(_coconut.typing.Tuple['_coconut_typevar_A_0', 'MVar[_Item[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('value', 'rest')  #24 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', rest: 'MVar[_Item[_coconut_typevar_A_0]]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def rest(self) -> 'MVar[_Item[_coconut_typevar_A_0]]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields__Item(_coconut.NamedTuple("_Item", [("value", '_coconut_typevar_A_0'), ("rest", 'MVar[_Item[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class _Item(_coconut_data_fields__Item[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('value', 'rest')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        value: _coconut_typevar_A_0  #24 (line in Coconut source)
        rest: MVar[_Item[_coconut_typevar_A_0]]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, rest,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'rest'))  #24 (line in Coconut source)


#: a stream of items, ending in an empty MVar for the next one to be written
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    _Stream = _coconut.TypeAliasType("_Stream", 'MVar[_Item[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _Stream = _coconut_type_alias('_Stream', 'MVar[_Item[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #28 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Chan(_coconut.typing.Tuple['MVar[_Stream[_coconut_typevar_A_2]]', 'MVar[_Stream[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #31 (line in Coconut source)
        __match_args__ = ('read_end', 'write_end')  #31 (line in Coconut source)
        def __new__(cls, read_end: 'MVar[_Stream[_coconut_typevar_A_2]]', write_end: 'MVar[_Stream[_coconut_typevar_A_2]]'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def read_end(self) -> 'MVar[_Stream[_coconut_typevar_A_2]]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def write_end(self) -> 'MVar[_Stream[_coconut_typevar_A_2]]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Chan(_coconut.NamedTuple("Chan", [("read_end", 'MVar[_Stream[_coconut_typevar_A_2]]'), ("write_end", 'MVar[_Stream[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Chan(_coconut_data_fields_Chan[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #31 (line in Coconut source)
    """
    data Chan a = Chan (MVar (Stream a)) (MVar (Stream a))
    -- as in base, a linked list of MVars, with an MVar for each end
    """  #35 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('read_end', 'write_end')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        read_end: MVar[_Stream[_coconut_typevar_A_2]]  #31 (line in Coconut source)
        write_end: MVar[_Stream[_coconut_typevar_A_2]]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (read_end, write_end,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #37 (line in Coconut source)
        return (isinstance)(other, Chan) and self.read_end is other.read_end  #38 (line in Coconut source)


    def __hash__(self) -> int:  #40 (line in Coconut source)
        return hash(self.read_end)  #40 (line in Coconut source)


    def __repr__(self) -> str:  #42 (line in Coconut source)
        return "<Chan>"  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('read_end', 'write_end'))  #42 (line in Coconut source)

@do  #45 (line in Coconut source)
async def _new_chan() -> IO[Chan[T.Any]]:  #46 (line in Coconut source)
    hole = await newEmptyMVar  #47 (line in Coconut source)
    read_end = await newMVar(hole)  #48 (line in Coconut source)
    write_end = await newMVar(hole)  #49 (line in Coconut source)
    return IO.__pure__(Chan(read_end, write_end))  #50 (line in Coconut source)


#: newChan :: IO (Chan a)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_chan)  #45 (line in Coconut source)


newChan: IO[Chan[T.Any]] = _new_chan()  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #58 (line in Coconut source)

@do  #57 (line in Coconut source)
async def _write(chan: Chan[_coconut_typevar_A_3], x: _coconut_typevar_A_3) -> IO[Unit]:  #58 (line in Coconut source)
    new_hole: _Stream[_coconut_typevar_A_3] = await newEmptyMVar  #59 (line in Coconut source)
    old_hole = await takeMVar(chan.write_end)  #60 (line in Coconut source)
    await putMVar(old_hole, _Item(x, new_hole))  #61 (line in Coconut source)
    return putMVar(chan.write_end, new_hole)  #62 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #57 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def writeChan(chan: Chan[_coconut_typevar_A_4], x: _coconut_typevar_A_4) -> IO[Unit]:  #65 (line in Coconut source)
    """
    writeChan :: Chan a -> a -> IO ()
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(mask_)(_write(chan, x))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeChan)  #65 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #76 (line in Coconut source)
def readChan(chan: Chan[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #72 (line in Coconut source)
    """
    readChan :: Chan a -> IO a
    -- blocks until a value is available
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(modifyMVar)(  #77 (line in Coconut source)
        chan.read_end,  #78 (line in Coconut source)
        lambda stream: (bind)(readMVar(stream), (lambda item: IO.__pure__((item.rest, item.value)))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readChan)  #72 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #84 (line in Coconut source)

@do  #83 (line in Coconut source)
async def _dup(chan: Chan[_coconut_typevar_A_6]) -> IO[Chan[_coconut_typevar_A_6]]:  #84 (line in Coconut source)
    hole = await readMVar(chan.write_end)  #85 (line in Coconut source)
    read_end = await newMVar(hole)  #86 (line in Coconut source)
    return IO.__pure__(Chan(read_end, chan.write_end))  #87 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dup)  #83 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def dupChan(chan: Chan[_coconut_typevar_A_7]) -> IO[Chan[_coconut_typevar_A_7]]:  #90 (line in Coconut source)
    """
    dupChan :: Chan a -> IO (Chan a)
    -- a channel that starts empty and gets everything that's written to
    --  either channel from now on (so channels can broadcast)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_dup)(chan)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupChan)  #90 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def getChanContents(chan: Chan[_coconut_typevar_A_8]) -> IO[_coconut.typing.Iterable[_coconut_typevar_A_8]]:  #99 (line in Coconut source)
    """
    getChanContents :: Chan a -> IO [a]
    -- a lazy (infinite) list of the values written to the channel
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (unIO(readChan(chan)) for _ in count()))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getChanContents)  #99 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def writeList2Chan(chan: Chan[_coconut_typevar_A_9], xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> IO[Unit]:  #107 (line in Coconut source)
    """
    writeList2Chan :: Chan a -> [a] -> IO ()
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_partial(writeChan, chan), xs)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeList2Chan)  #107 (line in Coconut source)


__all__ = [  #114 (line in Coconut source)
    "Chan",  #115 (line in Coconut source)
    "newChan",  #116 (line in Coconut source)
    "writeChan",  #117 (line in Coconut source)
    "readChan",  #118 (line in Coconut source)
    "dupChan",  #119 (line in Coconut source)
    "getChanContents",  #120 (line in Coconut source)
    "writeList2Chan"]  #121 (line in Coconut source)
