#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdd15ea5a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Concurrent/Broadcast.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Broadcast (the concurrent-extra package): telling all of
the threads that are listening something at once. Import it qualified:

    import prelude.Control.Concurrent.Broadcast as Broadcast

    news = await Broadcast.new
    await forkIO(Broadcast.listen(news) `bind` print)
    await Broadcast.broadcast(news, "it's over")

(Haskell's keeps a list of an MVar for each listener. Here, they all read the
same TMVar, which is replaced by an empty one when it's time to listen to
something new, so nothing has to be taken back when one of them gives up.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import isEmptyTMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newTMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newTMVarIO  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryReadTMVar  #19 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import TVar  #30 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #30 (line in Coconut source)
from prelude.Control.Monad import unless  #31 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #32 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #32 (line in Coconut source)
from prelude.System.Timeout import timeout  #33 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Broadcast(_coconut.typing.Tuple['TVar[TMVar[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('current',)  #36 (line in Coconut source)
        def __new__(cls, current: 'TVar[TMVar[_coconut_typevar_A_0]]'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def current(self) -> 'TVar[TMVar[_coconut_typevar_A_0]]':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Broadcast(_coconut.NamedTuple("Broadcast", [("current", 'TVar[TMVar[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Broadcast(_coconut_data_fields_Broadcast[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    """
    data Broadcast a
    -- either silent, or broadcasting a value to whoever listens
    """  #40 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('current',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        current: TVar[TMVar[_coconut_typevar_A_0]]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (current,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    def __repr__(self) -> str:  #41 (line in Coconut source)
        return "<Broadcast>"  #41 (line in Coconut source)


    #: new :: IO (Broadcast a) -- a silent one

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('current',))  #41 (line in Coconut source)

new: IO[Broadcast] = newEmptyTMVarIO.__bind__(newTVarIO).__fmap__(Broadcast)  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def newBroadcasting(value: _coconut_typevar_A_1) -> IO[Broadcast[_coconut_typevar_A_1]]:  #48 (line in Coconut source)
    """
    newBroadcasting :: a -> IO (Broadcast a)
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(newTMVarIO(value).__bind__(newTVarIO).__fmap__)(lambda cell: Broadcast(cell))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newBroadcasting)  #48 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def _current(b: Broadcast[_coconut_typevar_A_2]) -> IO[TMVar[_coconut_typevar_A_2]]:  #55 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(readTVar(b.current))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_current)  #55 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def listen(b: Broadcast[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #58 (line in Coconut source)
    """
    listen :: Broadcast a -> IO a
    -- what's being broadcast, or else what's broadcast next
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(_current(b).__bind__)(lambda cell: atomically(readTMVar(cell)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listen)  #58 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def tryListen(b: Broadcast[_coconut_typevar_A_4]) -> IO[Maybe[_coconut_typevar_A_4]]:  #66 (line in Coconut source)
    """
    tryListen :: Broadcast a -> IO (Maybe a) -- Nothing if it's silent
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(_current(b).__bind__)(lambda cell: atomically(tryReadTMVar(cell)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryListen)  #66 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #73 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def listenTimeout(b: Broadcast[_coconut_typevar_A_5], micros: int) -> IO[Maybe[_coconut_typevar_A_5]]:  #73 (line in Coconut source)
    """
    listenTimeout :: Broadcast a -> Integer -> IO (Maybe a)
    -- for this many microseconds at most
    """  #77 (line in Coconut source)

    @do  #79 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Maybe": lambda: not TYPE_CHECKING and Maybe, "_coconut_typevar_A_5": lambda: not TYPE_CHECKING and _coconut_typevar_A_5})  #80 (line in Coconut source)
    async def listened() -> IO[Maybe[_coconut_typevar_A_5]]:  #80 (line in Coconut source)
        cell = await _current(b)  #81 (line in Coconut source)
        now = await atomically(tryReadTMVar(cell))  #82 (line in Coconut source)
        _coconut_case_match_to_0 = now  #83 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #84 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #84 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #84 (line in Coconut source)
                _coconut_case_match_check_0 = True  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                assert _coconut.isinstance(now, Just)  #84 (line in Coconut source)
            return IO.__pure__(now)  #84 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
                return timeout(max(micros, 0), atomically(readTMVar(cell)))  #85 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
            if TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #83 (line in Coconut source)
                    _coconut.match_already_handled()  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #83 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #83 (line in Coconut source)

        raise _coconut_MatchError('return match now:', _coconut_case_match_to_0)  #83 (line in Coconut source)


    return _coconut_tail_call_of(listened)()  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listenTimeout)  #73 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #91 (line in Coconut source)

@do  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
async def _tell(b: Broadcast[_coconut_typevar_A_6], value: _coconut_typevar_A_6) -> STM[bool]:  #91 (line in Coconut source)
    """Tells the listeners, if it was silent, and says whether it was."""  #92 (line in Coconut source)
    cell = await readTVar(b.current)  #93 (line in Coconut source)
    silent = await isEmptyTMVar(cell)  #94 (line in Coconut source)
    if silent:  #95 (line in Coconut source)
        await putTMVar(cell, value)  #96 (line in Coconut source)
    return STM.__pure__(silent)  #97 (line in Coconut source)



_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def broadcast(b: Broadcast[_coconut_typevar_A_7], value: _coconut_typevar_A_7) -> IO[Unit]:  #100 (line in Coconut source)
    """
    broadcast :: Broadcast a -> a -> IO ()
    -- to those that are listening, and those that will, until it's silenced
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_tell(b, value).__bind__(lambda silent: unless(  #105 (line in Coconut source)
        silent, newTMVar(value).__bind__(_coconut_partial(writeTVar, b.current)))))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(broadcast)  #100 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _be_silent(b: Broadcast) -> STM[Unit]:  #110 (line in Coconut source)
    return _coconut_tail_call_of(newEmptyTMVar.__bind__)(_coconut_partial(writeTVar, b.current))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_be_silent)  #110 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def signal(b: Broadcast[_coconut_typevar_A_8], value: _coconut_typevar_A_8) -> IO[Unit]:  #113 (line in Coconut source)
    """
    signal :: Broadcast a -> a -> IO ()
    -- only to those that are listening, and is silent then
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(_tell(b, value).__bind__(lambda _: _be_silent(b)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signal)  #113 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def silence(b: Broadcast) -> IO[Unit]:  #121 (line in Coconut source)
    """
    silence :: Broadcast a -> IO ()
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #125 (line in Coconut source)
        readTVar(b.current)  #126 (line in Coconut source)
        .__bind__(isEmptyTMVar)  #127 (line in Coconut source)
        .__bind__(lambda silent: unless(silent, _be_silent(b))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(silence)  #121 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "Broadcast",  #133 (line in Coconut source)
    "new",  #134 (line in Coconut source)
    "newBroadcasting",  #135 (line in Coconut source)
    "listen",  #136 (line in Coconut source)
    "tryListen",  #137 (line in Coconut source)
    "listenTimeout",  #138 (line in Coconut source)
    "broadcast",  #139 (line in Coconut source)
    "signal",  #140 (line in Coconut source)
    "silence"]  #141 (line in Coconut source)
