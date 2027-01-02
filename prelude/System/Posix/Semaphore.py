#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9bcb6ac4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/System/Posix/Semaphore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.Semaphore: semaphores that processes find by a name, such as
"/printers". For threads, there's Control.Concurrent.QSem.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import ctypes as _ctypes  #6 (line in Coconut source)
import functools as _functools  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import time as _time  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
import weakref as _weakref  #11 (line in Coconut source)

from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #15 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #17 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #17 (line in Coconut source)


@deriving(Ord, Read)  #20 (line in Coconut source)
class OpenSemFlags(_coconut.NamedTuple("OpenSemFlags", [("semCreate", 'bool'), ("semExclusive", 'bool')])):  #21 (line in Coconut source)
    """
    data OpenSemFlags = OpenSemFlags { semCreate, semExclusive :: Bool }
    """  #24 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('semCreate', 'semExclusive')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        semCreate: bool  #21 (line in Coconut source)
        semExclusive: bool  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (semCreate, semExclusive,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    def __new__(cls, semCreate: bool=False, semExclusive: bool=False):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (semCreate, semExclusive))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #21 (line in Coconut source)
        _field_defaults = {"semCreate": __new__.__defaults__[0], "semExclusive": __new__.__defaults__[1]}  #21 (line in Coconut source)
    __record_syntax__ = True  #25 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('semCreate', 'semExclusive'))  #25 (line in Coconut source)

@_functools.lru_cache(maxsize=None)  #28 (line in Coconut source)
@_coconut_lazy_annotated  #29 (line in Coconut source)
def _library() -> T.Any:  #29 (line in Coconut source)
    """C's library, with the types that sem_open needs."""  #30 (line in Coconut source)
    found = [  #31 (line in Coconut source)
        library  #32 (line in Coconut source)
        for library in map(_load, (None, "libpthread.so.0", "librt.so.1"))  #33 (line in Coconut source)
        if hasattr(library, "sem_open")]  #34 (line in Coconut source)
    if not found:  #36 (line in Coconut source)
        raise AttributeError("sem_open")  #37 (line in Coconut source)
    library: T.Any = found[0]  #38 (line in Coconut source)
    library.sem_open.restype = _ctypes.c_void_p  # NOQA (saying what it returns)  #39 (line in Coconut source)
    library.sem_open.argtypes = [_ctypes.c_char_p, _ctypes.c_int]  # NOQA (and that the rest are C's ...)  #40 (line in Coconut source)
    return library  #41 (line in Coconut source)



def _load(name: _coconut.typing.Optional[str]) -> T.Any:  #44 (line in Coconut source)
    try:  #45 (line in Coconut source)
        return _ctypes.CDLL(name, use_errno=True)  #46 (line in Coconut source)
    except (OSError, TypeError):  # (there's no such library, or it's Windows)  #47 (line in Coconut source)
        return None  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #44 (line in Coconut source)


class Semaphore():  #51 (line in Coconut source)
    """
    newtype Semaphore
    -- is closed when nothing refers to it any more
    """  #55 (line in Coconut source)
    __slots__ = ("address", "__weakref__")  #56 (line in Coconut source)

    def __init__(self, address: int) -> None:  #58 (line in Coconut source)
        self.address = address  # NOQA (initialization)  #59 (line in Coconut source)
        _weakref.finalize(self, _library().sem_close, _ctypes.c_void_p(address))  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def _failed(path: _coconut.typing.Optional[str]) -> OSError:  #63 (line in Coconut source)
    """The error that C's library notes."""  #64 (line in Coconut source)
    _coconut_where_code_0 = _ctypes.get_errno()  #66 (line in Coconut source)


    return _coconut_tail_call_of(OSError)(_coconut_where_code_0, _os.strerror(_coconut_where_code_0), *(() if path is None else (path,)))  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #63 (line in Coconut source)


def _call(name: str, sem: Semaphore, *args: T.Any) -> None:  #69 (line in Coconut source)
    if getattr(_library(), name)(_ctypes.c_void_p(sem.address), *args):  #70 (line in Coconut source)
        raise _failed(None)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #69 (line in Coconut source)


def _open(name: str, flags: OpenSemFlags, mode: int, value: int) -> Semaphore:  #74 (line in Coconut source)
    address = _library().sem_open(  #75 (line in Coconut source)
        _os.fsencode(name),  #76 (line in Coconut source)
        (_os.O_CREAT if flags.semCreate else 0)  #77 (line in Coconut source)
        | (_os.O_EXCL if flags.semExclusive else 0),  #78 (line in Coconut source)
        _ctypes.c_uint(mode),  #79 (line in Coconut source)
        _ctypes.c_uint(value))  #80 (line in Coconut source)
    if address in (None, _ctypes.c_void_p(-1).value):  #82 (line in Coconut source)
        raise _failed(name)  #83 (line in Coconut source)
    return Semaphore(address)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #74 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def semOpen(name: str, flags: OpenSemFlags, mode: int, value: int) -> IO[Semaphore]:  #87 (line in Coconut source)
    """
    semOpen :: String -> OpenSemFlags -> FileMode -> Int -> IO Semaphore
    -- the mode and value are for a new one
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("semOpen", lambda: _open(name, flags, mode, value))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semOpen)  #87 (line in Coconut source)


def _unlink(name: str) -> None:  #95 (line in Coconut source)
    if _library().sem_unlink(_os.fsencode(name)):  #96 (line in Coconut source)
        raise _failed(name)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlink)  #95 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def semUnlink(name: str) -> IO[Unit]:  #100 (line in Coconut source)
    """
    semUnlink :: String -> IO ()
    -- its name can be used for another one, but it's there as long as it's open
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("semUnlink", lambda: _unlink(name))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semUnlink)  #100 (line in Coconut source)


def _try_wait(sem: Semaphore) -> bool:  #108 (line in Coconut source)
    try:  #109 (line in Coconut source)
        _call("sem_trywait", sem)  #110 (line in Coconut source)
        return True  #111 (line in Coconut source)
    except (BlockingIOError, InterruptedError):  #112 (line in Coconut source)
        return False  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_try_wait)  #108 (line in Coconut source)


def _wait(sem: Semaphore) -> None:  #116 (line in Coconut source)
    while not _try_wait(sem):  #117 (line in Coconut source)
        _interruptible_point()  #118 (line in Coconut source)
        _time.sleep(0.005)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #116 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def semWait(sem: Semaphore) -> IO[Unit]:  #122 (line in Coconut source)
    """
    semWait :: Semaphore -> IO ()
    -- waits until its value isn't 0, and makes it less by 1; exceptions from
    --  other threads can interrupt it, as they can all of these
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("semWait", lambda: _wait(sem))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semWait)  #122 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def semWaitInterruptible(sem: Semaphore) -> IO[bool]:  #131 (line in Coconut source)
    """
    semWaitInterruptible :: Semaphore -> IO Bool
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(semWait(sem).__fmap__)(const(True))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semWaitInterruptible)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def semTryWait(sem: Semaphore) -> IO[bool]:  #138 (line in Coconut source)
    """
    semTryWait :: Semaphore -> IO Bool
    -- False if it would have to wait
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("semTryWait", lambda: _try_wait(sem))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semTryWait)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def semThreadWait(sem: Semaphore) -> IO[Unit]:  #146 (line in Coconut source)
    """
    semThreadWait :: Semaphore -> IO ()
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(semWait)(sem)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semThreadWait)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def semPost(sem: Semaphore) -> IO[Unit]:  #153 (line in Coconut source)
    """
    semPost :: Semaphore -> IO ()
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("semPost", lambda: _call("sem_post", sem))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semPost)  #153 (line in Coconut source)


def _value(sem: Semaphore) -> int:  #160 (line in Coconut source)
    value = _ctypes.c_int()  #161 (line in Coconut source)
    _call("sem_getvalue", sem, _ctypes.byref(value))  #162 (line in Coconut source)
    return value.value  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #160 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def semGetValue(sem: Semaphore) -> IO[int]:  #166 (line in Coconut source)
    """
    semGetValue :: Semaphore -> IO Int
    -- macOS can't say, which is an IOError
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("semGetValue", lambda: _value(sem))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(semGetValue)  #166 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "OpenSemFlags",  #175 (line in Coconut source)
    "Semaphore",  #176 (line in Coconut source)
    "semGetValue",  #177 (line in Coconut source)
    "semOpen",  #178 (line in Coconut source)
    "semPost",  #179 (line in Coconut source)
    "semThreadWait",  #180 (line in Coconut source)
    "semTryWait",  #181 (line in Coconut source)
    "semUnlink",  #182 (line in Coconut source)
    "semWait",  #183 (line in Coconut source)
    "semWaitInterruptible"]  #184 (line in Coconut source)
