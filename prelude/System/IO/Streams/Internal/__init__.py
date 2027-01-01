#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x71fb7299

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/System/IO/Streams/Internal/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.Internal (the io-streams package): input and output streams,
and generators and consumers, which are written as if they were in charge.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #22 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #22 (line in Coconut source)
from prelude.Control.Monad import unless  #23 (line in Coconut source)
from prelude.Control.Monad import when  #23 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #24 (line in Coconut source)
from prelude.Data.IORef import readIORef  #24 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #24 (line in Coconut source)
from prelude.Data.Maybe import isNothing  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_InputStream(_coconut.typing.Tuple['IO[Maybe[_coconut_typevar_A_0]]', '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('runRead', 'runUnRead')  #28 (line in Coconut source)
        def __new__(cls, runRead: 'IO[Maybe[_coconut_typevar_A_0]]', runUnRead: '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[Unit]]'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def runRead(self) -> 'IO[Maybe[_coconut_typevar_A_0]]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def runUnRead(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[Unit]]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_InputStream(_coconut.NamedTuple("InputStream", [("runRead", 'IO[Maybe[_coconut_typevar_A_0]]'), ("runUnRead", '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class InputStream(_coconut_data_fields_InputStream[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data InputStream a
    -- something to read values from, until there's nothing
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('runRead', 'runUnRead')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        runRead: IO[Maybe[_coconut_typevar_A_0]]  #28 (line in Coconut source)
        runUnRead: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[Unit]]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runRead, runUnRead,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __repr__(self) -> str:  #34 (line in Coconut source)
        return "<InputStream>"  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runRead', 'runUnRead'))  #34 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_OutputStream(_coconut.typing.Tuple['_coconut.typing.Callable[[Maybe[_coconut_typevar_A_1]], IO[Unit]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
        __match_args__ = ('runWrite',)  #37 (line in Coconut source)
        def __new__(cls, runWrite: '_coconut.typing.Callable[[Maybe[_coconut_typevar_A_1]], IO[Unit]]'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def runWrite(self) -> '_coconut.typing.Callable[[Maybe[_coconut_typevar_A_1]], IO[Unit]]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_OutputStream(_coconut.NamedTuple("OutputStream", [("runWrite", '_coconut.typing.Callable[[Maybe[_coconut_typevar_A_1]], IO[Unit]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class OutputStream(_coconut_data_fields_OutputStream[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #37 (line in Coconut source)
    """
    data OutputStream a
    -- something to write values to, and then nothing, at the end
    """  #41 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('runWrite',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        runWrite: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_1]], IO[Unit]]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWrite,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    def __repr__(self) -> str:  #43 (line in Coconut source)
        return "<OutputStream>"  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runWrite',))  #43 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    StreamPair = _coconut.TypeAliasType("StreamPair", '(_coconut.typing.Tuple[InputStream[_coconut_typevar_A_2], OutputStream[_coconut_typevar_A_2]])', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    StreamPair = _coconut_type_alias('StreamPair', '(_coconut.typing.Tuple[InputStream[_coconut_typevar_A_2], OutputStream[_coconut_typevar_A_2]])', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #46 (line in Coconut source)



# Reading and writing:


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #52 (line in Coconut source)

def read(stream: InputStream[_coconut_typevar_A_3]) -> IO[Maybe[_coconut_typevar_A_3]]:  #52 (line in Coconut source)
    """
    read :: InputStream a -> IO (Maybe a)
    -- the next value, or nothing at the end
    """  #56 (line in Coconut source)
    return stream.runRead  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #52 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def unRead(x: _coconut_typevar_A_4, stream: InputStream[_coconut_typevar_A_4]) -> IO[Unit]:  #60 (line in Coconut source)
    """
    unRead :: a -> InputStream a -> IO ()
    -- puts a value back, to be read next
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(stream.runUnRead)(x)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unRead)  #60 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def peek(stream: InputStream[_coconut_typevar_A_5]) -> IO[Maybe[_coconut_typevar_A_5]]:  #68 (line in Coconut source)
    """
    peek :: InputStream a -> IO (Maybe a)
    -- the next value, which stays there
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(read(stream).__bind__)(lambda x: (bind)(mapM_(_coconut_complex_partial(unRead, {1: stream}, 2, ()), x), (lambda _: pure(x))))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peek)  #68 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def write(x: Maybe[_coconut_typevar_A_6], stream: OutputStream[_coconut_typevar_A_6]) -> IO[Unit]:  #76 (line in Coconut source)
    """
    write :: Maybe a -> OutputStream a -> IO ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(stream.runWrite)(x)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #76 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def writeTo(stream: OutputStream[_coconut_typevar_A_7], x: Maybe[_coconut_typevar_A_7]) -> IO[Unit]:  #83 (line in Coconut source)
    """
    writeTo :: OutputStream a -> Maybe a -> IO ()
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(stream.runWrite)(x)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTo)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def atEOF(stream: InputStream[T.Any]) -> IO[bool]:  #90 (line in Coconut source)
    """
    atEOF :: InputStream a -> IO Bool
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(peek(stream).__fmap__)(isNothing)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atEOF)  #90 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def _reading(stream: InputStream[_coconut_typevar_A_8], at_end: IO[_coconut_typevar_B_0], func: _coconut.typing.Callable[[_coconut_typevar_A_8], IO[_coconut_typevar_B_0]]) -> IO[_coconut_typevar_B_0]:  #97 (line in Coconut source)
    """Does something with the next value, or something else at the end."""  #98 (line in Coconut source)
    return _coconut_tail_call_of(read(stream).__bind__)(_coconut_partial(maybe, at_end, func))  #99 (line in Coconut source)


# Making streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #97 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #105 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def makeInputStream(action: IO[Maybe[_coconut_typevar_A_9]]) -> IO[InputStream[_coconut_typevar_A_9]]:  #105 (line in Coconut source)
    """
    makeInputStream :: IO (Maybe a) -> IO (InputStream a)
    -- from what reads the next value, which isn't run again once there's
    --  been nothing
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(False).__bind__)(lambda done: newIORef(_none_back).__fmap__(  #111 (line in Coconut source)
        lambda back: InputStream(  #112 (line in Coconut source)
            _grab(action, done, back), lambda x: modifyIORef(back, (lambda xs: (x, xs))))))  #113 (line in Coconut source)


# Values that have been put back, last first: (x, rest), or None.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeInputStream)  #105 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    _Back = _coconut.TypeAliasType("_Back", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Back])]')  # type: _coconut.typing.TypeAlias  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    _Back = _coconut_type_alias('_Back', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Back])]', _coconut.globals())  #119 (line in Coconut source)


_none_back: _Back = None  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _grab(action: IO[Maybe[T.Any]], done: T.Any, back: T.Any) -> IO[Maybe[T.Any]]:  #124 (line in Coconut source)
    fresh = action.__bind__(  #125 (line in Coconut source)
        lambda x: (bind)(when(isNothing(x), writeIORef(done, True)), (lambda _: pure(x))))  #126 (line in Coconut source)
    at_front = readIORef(done).__bind__(lambda ended: pure(nothing) if ended else fresh)  #128 (line in Coconut source)
    return _coconut_tail_call_of(readIORef(back).__bind__)(  #129 (line in Coconut source)
        lambda xs: at_front if xs is None else (bind)(writeIORef(back, xs[1]),  #130 (line in Coconut source)
            (lambda _: pure(Just(xs[0])))))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grab)  #124 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def makeOutputStream(func: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_10]], IO[Unit]]) -> IO[OutputStream[_coconut_typevar_A_10]]:  #136 (line in Coconut source)
    """
    makeOutputStream :: (Maybe a -> IO ()) -> IO (OutputStream a)
    -- from what writes a value, which isn't called again after nothing
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(False).__fmap__)(lambda closed: OutputStream(  #141 (line in Coconut source)
        lambda x: readIORef(closed).__bind__(  #142 (line in Coconut source)
            _coconut_complex_partial(unless, {1:  #143 (line in Coconut source)
                (bind)(when(isNothing(x), writeIORef(closed, True)), (lambda _: func(x)))}, 2, ()))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeOutputStream)  #136 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def nullInput() -> IO[InputStream[T.Any]]:  #150 (line in Coconut source)
    """
    nullInput :: IO (InputStream a)
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(makeInputStream)(IO(lambda: nothing))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullInput)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def nullOutput() -> IO[OutputStream[T.Any]]:  #157 (line in Coconut source)
    """
    nullOutput :: IO (OutputStream a)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(makeOutputStream)(lambda _: IO(lambda: ()))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullOutput)  #157 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def lockingInputStream(stream: InputStream[_coconut_typevar_A_11]) -> IO[InputStream[_coconut_typevar_A_11]]:  #164 (line in Coconut source)
    """
    lockingInputStream :: InputStream a -> IO (InputStream a)
    -- a stream that several threads can read
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(newMVar(()).__fmap__)(lambda lock: InputStream(  #169 (line in Coconut source)
        withMVar(lock, lambda _: read(stream)),  #170 (line in Coconut source)
        lambda x: withMVar(lock, lambda _: unRead(x, stream))))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lockingInputStream)  #164 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def lockingOutputStream(stream: OutputStream[_coconut_typevar_A_12]) -> IO[OutputStream[_coconut_typevar_A_12]]:  #175 (line in Coconut source)
    """
    lockingOutputStream :: OutputStream a -> IO (OutputStream a)
    -- a stream that several threads can write to
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(newMVar(()).__bind__)(lambda lock: makeOutputStream(  #180 (line in Coconut source)
        lambda x: withMVar(lock, lambda _: write(x, stream))))  #181 (line in Coconut source)


# Joining streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lockingOutputStream)  #175 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def connect(source: InputStream[_coconut_typevar_A_13], sink: OutputStream[_coconut_typevar_A_13]) -> IO[Unit]:  #188 (line in Coconut source)
    """
    connect :: InputStream a -> OutputStream a -> IO ()
    -- writes all of one to the other, and its end too
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(supply(source, sink).__bind__)(lambda _: write(nothing, sink))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #188 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #199 (line in Coconut source)
def connectTo(sink: OutputStream[_coconut_typevar_A_14], source: InputStream[_coconut_typevar_A_14]) -> IO[Unit]:  #196 (line in Coconut source)
    """
    connectTo :: OutputStream a -> InputStream a -> IO ()
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source, sink)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectTo)  #196 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def supply(source: InputStream[_coconut_typevar_A_15], sink: OutputStream[_coconut_typevar_A_15]) -> IO[Unit]:  #203 (line in Coconut source)
    """
    supply :: InputStream a -> OutputStream a -> IO ()
    -- like connect, but there can be more to write afterwards
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(_reading)(  #208 (line in Coconut source)
        source,  #209 (line in Coconut source)
        IO(lambda: ()),  #210 (line in Coconut source)
        lambda x: write(Just(x), sink).__bind__(lambda _: supply(source, sink)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(supply)  #203 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #218 (line in Coconut source)
def supplyTo(sink: OutputStream[_coconut_typevar_A_16], source: InputStream[_coconut_typevar_A_16]) -> IO[Unit]:  #215 (line in Coconut source)
    """
    supplyTo :: OutputStream a -> InputStream a -> IO ()
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(supply)(source, sink)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(supplyTo)  #215 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def appendInputStream(  #222 (line in Coconut source)
    first: InputStream[_coconut_typevar_A_17],  #223 (line in Coconut source)
    second: InputStream[_coconut_typevar_A_17]  #224 (line in Coconut source)
    ) -> IO[InputStream[_coconut_typevar_A_17]]:  #225 (line in Coconut source)
    """
    appendInputStream :: InputStream a -> InputStream a -> IO (InputStream a)
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(concatInputStreams)([first, second])  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendInputStream)  #222 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #232 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def concatInputStreams(streams: _coconut.typing.Iterable[InputStream[_coconut_typevar_A_18]]) -> IO[InputStream[_coconut_typevar_A_18]]:  #232 (line in Coconut source)
    """
    concatInputStreams :: [InputStream a] -> IO (InputStream a)
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(tuple(streams)).__bind__)(lambda ref: makeInputStream(  #236 (line in Coconut source)
        readIORef(ref).__bind__(_coconut_partial(_first_of, ref))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatInputStreams)  #232 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def _first_of(ref: T.Any, streams: T.Tuple[InputStream[T.Any], ...]) -> IO[Maybe[T.Any]]:  #241 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((streams,)))  #243 (line in Coconut source)
        if _coconut.isinstance(streams, _coconut.abc.Sequence) and _coconut.len(streams) == 0:  #243 (line in Coconut source)
            return IO(lambda: nothing)  #243 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((streams,)))  #244 (line in Coconut source)
        if _coconut.isinstance(streams, _coconut.abc.Sequence) and _coconut.len(streams) >= 1:  #244 (line in Coconut source)
            stream = streams[0]  # pyright: ignore[reportGeneralTypeIssues]  #244 (line in Coconut source)
            rest = _coconut.tuple(streams)[1:]  #244 (line in Coconut source)
            return _reading(  #244 (line in Coconut source)
                stream,  #245 (line in Coconut source)
                writeIORef(ref, rest).__bind__(lambda _: _first_of(ref, rest)),  #246 (line in Coconut source)
                _coconut_base_compose(Just, (pure, 0, False)))  #247 (line in Coconut source)


        # Generators:


        raise _coconut.NotImplementedError  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('2 ref, streams', {"ref": 'T.Any', "streams": 'T.Tuple[InputStream[T.Any], ...]', "return": 'IO[Maybe[T.Any]]'})  #241 (line in Coconut source)
    def _first_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        if not _coconut_match_check_0:  #243 (line in Coconut source)
            if not TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #243 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #243 (line in Coconut source)
                if _coconut_match_args_len == 2:  #243 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #243 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_0 = True  #243 (line in Coconut source)
                if _coconut_match_check_0:  #243 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #243 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)

                    return _coconut_tail_call_of(IO)(lambda: nothing)  #243 (line in Coconut source)

        if not _coconut_match_check_0:  #244 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #244 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ref" not in _coconut_match_kwargs):  #244 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_args[0]  #244 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #244 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #244 (line in Coconut source)
                        _coconut_match_set_name_stream = _coconut_match_temp_1[0]  #244 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.tuple(_coconut_match_temp_1)[1:]  #244 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_2  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_0 = True  #244 (line in Coconut source)
                if _coconut_match_check_0:  #244 (line in Coconut source)
                    ref = _coconut_match_set_name_ref  #244 (line in Coconut source)
                    stream = _coconut_match_set_name_stream  #244 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #244 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #244 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(ref, (stream,) + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)

                    return _coconut_tail_call_of(_reading)(  #244 (line in Coconut source)
                        stream,  #245 (line in Coconut source)
                        writeIORef(ref, rest).__bind__(lambda _: _first_of(ref, rest)),  #246 (line in Coconut source)
                        _coconut_base_compose(Just, (pure, 0, False)))  #247 (line in Coconut source)






        if _coconut_match_check_0 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _first_of', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #254 (line in Coconut source)
_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #254 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #261 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #269 (line in Coconut source)
if TYPE_CHECKING:  #254 (line in Coconut source)
    class _coconut_data_fields_Generator(_coconut.typing.Tuple['IO[Either[(_coconut.typing.Tuple[_coconut_typevar_R_0, Generator[_coconut_typevar_R_0, _coconut_typevar_A_19]]), _coconut_typevar_A_19]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_19]):  #254 (line in Coconut source)
        __match_args__ = ('runGenerator',)  #254 (line in Coconut source)
        def __new__(cls, runGenerator: 'IO[Either[(_coconut.typing.Tuple[_coconut_typevar_R_0, Generator[_coconut_typevar_R_0, _coconut_typevar_A_19]]), _coconut_typevar_A_19]]'):  #254 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #254 (line in Coconut source)
        @_coconut.property  #254 (line in Coconut source)
        def runGenerator(self) -> 'IO[Either[(_coconut.typing.Tuple[_coconut_typevar_R_0, Generator[_coconut_typevar_R_0, _coconut_typevar_A_19]]), _coconut_typevar_A_19]]':  #254 (line in Coconut source)
            raise _coconut.NotImplementedError()  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    class _coconut_data_fields_Generator(_coconut.NamedTuple("Generator", [("runGenerator", 'IO[Either[(_coconut.typing.Tuple[_coconut_typevar_R_0, Generator[_coconut_typevar_R_0, _coconut_typevar_A_19]]), _coconut_typevar_A_19]]')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_19]):  #254 (line in Coconut source)
        __slots__ = ()  #254 (line in Coconut source)
class Generator(_coconut_data_fields_Generator[_coconut_typevar_R_0, _coconut_typevar_A_19], Monadic[_coconut_typevar_A_19], _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_19]):  #254 (line in Coconut source)
    """
    newtype Generator r a
    -- an action that can yield values of an input stream while it runs
    """  #258 (line in Coconut source)

    __slots__ = ()  #254 (line in Coconut source)
    _coconut_is_data = True  #254 (line in Coconut source)
    __match_args__ = ('runGenerator',)  #254 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #254 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #254 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #254 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #254 (line in Coconut source)
    def __eq__(self, other):  #254 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #254 (line in Coconut source)
    def __hash__(self):  #254 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #254 (line in Coconut source)
    if not TYPE_CHECKING:  #254 (line in Coconut source)
        runGenerator: IO[Either[(_coconut.typing.Tuple[_coconut_typevar_R_0, Generator[_coconut_typevar_R_0, _coconut_typevar_A_19]]), _coconut_typevar_A_19]]  #254 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #254 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #254 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #254 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #254 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #254 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runGenerator,) = _coconut.data_field_getters(1)  #254 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #254 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #254 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #254 (line in Coconut source)
        __iter_getitem__ = None  #254 (line in Coconut source)

    @staticmethod  #260 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Generator[T.Any, _coconut_typevar_B_1]:  #261 (line in Coconut source)
        return Generator(IO(lambda: Right(x)))  #261 (line in Coconut source)


    @staticmethod  #263 (line in Coconut source)
    def __liftIO__(io: IO[_coconut_typevar_B_2]) -> Generator[T.Any, _coconut_typevar_B_2]:  #264 (line in Coconut source)
        return Generator(io.__fmap__(Right))  #264 (line in Coconut source)


    @_coconut_tco  #266 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_19], _coconut_typevar_B_3]) -> Generator[_coconut_typevar_R_0, _coconut_typevar_B_3]:  #266 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(_coconut_base_compose(func, (Generator.__pure__, 0, False)))  #267 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_19], Generator[_coconut_typevar_R_0, _coconut_typevar_B_4]]) -> Generator[_coconut_typevar_R_0, _coconut_typevar_B_4]:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(IO(lambda: Left((x, rest.__bind__(func))))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #271 (line in Coconut source)
        else:  #270 (line in Coconut source)
            @_coconut_tco  #270 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #270 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
                if TYPE_CHECKING:  #270 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #270 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #270 (line in Coconut source)
                    x = _coconut.unmatched  #271 (line in Coconut source)
                    rest = _coconut.unmatched  #271 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #270 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #270 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #270 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #270 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #270 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #270 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_3[1]  #270 (line in Coconut source)
                if _coconut_match_kwargs:  #270 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #270 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #270 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #270 (line in Coconut source)
                return _coconut_tail_call_of(IO)(lambda: Left((x, rest.__bind__(func))))  #271 (line in Coconut source)

        return Generator(self.runGenerator.__bind__(_coconut_lambda_partial(either,  #270 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(IO(lambda: Left((x, rest.__bind__(func))))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #271 (line in Coconut source)
            lambda x: ((_asGenerator)(func(x))).runGenerator)))  #272 (line in Coconut source)


    def __repr__(self) -> str:  #275 (line in Coconut source)
        return "<Generator>"  #275 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runGenerator',))  #275 (line in Coconut source)

_nullGenerator: Generator[T.Any, Unit] = Generator(IO(lambda: Right(())))  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _asGenerator(m: T.Any) -> Generator[T.Any, T.Any]:  #281 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullGenerator)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asGenerator)  #281 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #284 (line in Coconut source)

def yield_(x: _coconut_typevar_R_1) -> Generator[_coconut_typevar_R_1, Unit]:  #284 (line in Coconut source)
    """
    yield :: r -> Generator r ()
    """  #287 (line in Coconut source)
    return Generator(IO(lambda: Left((x, _nullGenerator))))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #284 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #295 (line in Coconut source)
def fromGenerator(generator: Generator[_coconut_typevar_R_2, T.Any]) -> IO[InputStream[_coconut_typevar_R_2]]:  #291 (line in Coconut source)
    """
    fromGenerator :: Generator r a -> IO (InputStream r)
    -- runs only as far as what's read from it needs
    """  #295 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            gen = ref = _coconut.typing.cast(_coconut.typing.Any, None)  #297 (line in Coconut source)
        else:  #296 (line in Coconut source)
            try: gen = _coconut_lambda_locals_0['gen'] if 'gen' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #296 (line in Coconut source)
            except _coconut.NameError: pass  #296 (line in Coconut source)
            try: ref = _coconut_lambda_locals_0['ref'] if 'ref' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #296 (line in Coconut source)
            except _coconut.NameError: pass  #296 (line in Coconut source)
        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((bind)(writeIORef(ref, rest), (lambda _: pure(Just(x))))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #298 (line in Coconut source)
        else:  #296 (line in Coconut source)
            @_coconut_tco  #296 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #296 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
                if TYPE_CHECKING:  #296 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #296 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #296 (line in Coconut source)
                    x = _coconut.unmatched  #298 (line in Coconut source)
                    rest = _coconut.unmatched  #298 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #296 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #296 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #296 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4[0]  #296 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #296 (line in Coconut source)
                if _coconut_match_kwargs:  #296 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, rest))', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)
                x = _coconut_match_set_name_x  #296 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #296 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #296 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)
                return _coconut_tail_call_of((bind))(writeIORef(ref, rest), (lambda _: pure(Just(x))))  #298 (line in Coconut source)

        return _coconut_lambda_1  #296 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(_asGenerator(generator)).__bind__)(lambda ref: makeInputStream(  #296 (line in Coconut source)
        readIORef(ref).__bind__(lambda gen: gen.runGenerator.__bind__(_coconut_lambda_partial(either,  #297 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((bind)(writeIORef(ref, rest), (lambda _: pure(Just(x))))) for [x, rest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #298 (line in Coconut source)
        (lambda: (lambda: gen, lambda: ref, ))))),  #297 (line in Coconut source)
            lambda _: pure(nothing))))))  #299 (line in Coconut source)


# Consumers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromGenerator)  #291 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #307 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #307 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #316 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #319 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #321 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #324 (line in Coconut source)
if TYPE_CHECKING:  #307 (line in Coconut source)
    class _coconut_data_fields_Consumer(_coconut.typing.Tuple['IO[Either[_coconut.typing.Callable[[Maybe[_coconut_typevar_C_0]], Consumer[_coconut_typevar_C_0, _coconut_typevar_A_20]], _coconut_typevar_A_20]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_A_20]):  #307 (line in Coconut source)
        __match_args__ = ('runConsumer',)  #307 (line in Coconut source)
        def __new__(cls,  #307 (line in Coconut source)
            runConsumer: 'IO[Either[_coconut.typing.Callable[[Maybe[_coconut_typevar_C_0]], Consumer[_coconut_typevar_C_0, _coconut_typevar_A_20]], _coconut_typevar_A_20]]'):  #308 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #307 (line in Coconut source)
        @_coconut.property  #307 (line in Coconut source)
        def runConsumer(self) -> 'IO[Either[_coconut.typing.Callable[[Maybe[_coconut_typevar_C_0]], Consumer[_coconut_typevar_C_0, _coconut_typevar_A_20]], _coconut_typevar_A_20]]':  #307 (line in Coconut source)
            raise _coconut.NotImplementedError()  #307 (line in Coconut source)
else:  #307 (line in Coconut source)
    class _coconut_data_fields_Consumer(_coconut.NamedTuple("Consumer", [("runConsumer", 'IO[Either[_coconut.typing.Callable[[Maybe[_coconut_typevar_C_0]], Consumer[_coconut_typevar_C_0, _coconut_typevar_A_20]], _coconut_typevar_A_20]]')]), _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_A_20]):  #307 (line in Coconut source)
        __slots__ = ()  #307 (line in Coconut source)
class Consumer(_coconut_data_fields_Consumer[_coconut_typevar_C_0, _coconut_typevar_A_20],  #307 (line in Coconut source)
    Monadic[_coconut_typevar_A_20], _coconut.typing.Generic[_coconut_typevar_C_0, _coconut_typevar_A_20]):  #309 (line in Coconut source)
    """
    newtype Consumer c a
    -- an action that can await values that are written to an output stream
    """  #313 (line in Coconut source)

    __slots__ = ()  #307 (line in Coconut source)
    _coconut_is_data = True  #307 (line in Coconut source)
    __match_args__ = ('runConsumer',)  #307 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #307 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #307 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #307 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #307 (line in Coconut source)
    def __eq__(self, other):  #307 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #307 (line in Coconut source)
    def __hash__(self):  #307 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #307 (line in Coconut source)
    if not TYPE_CHECKING:  #307 (line in Coconut source)
        runConsumer: IO[Either[_coconut.typing.Callable[[Maybe[_coconut_typevar_C_0]], Consumer[_coconut_typevar_C_0, _coconut_typevar_A_20]], _coconut_typevar_A_20]]  #307 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #307 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #307 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #307 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #307 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #307 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConsumer,) = _coconut.data_field_getters(1)  #307 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #307 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #307 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #307 (line in Coconut source)
        __iter_getitem__ = None  #307 (line in Coconut source)

    @staticmethod  #315 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_5) -> Consumer[T.Any, _coconut_typevar_B_5]:  #316 (line in Coconut source)
        return Consumer(IO(lambda: Right(x)))  #316 (line in Coconut source)


    @staticmethod  #318 (line in Coconut source)
    def __liftIO__(io: IO[_coconut_typevar_B_6]) -> Consumer[T.Any, _coconut_typevar_B_6]:  #319 (line in Coconut source)
        return Consumer(io.__fmap__(Right))  #319 (line in Coconut source)


    @_coconut_tco  #321 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_20], _coconut_typevar_B_7]) -> Consumer[_coconut_typevar_C_0, _coconut_typevar_B_7]:  #321 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(_coconut_base_compose(func, (Consumer.__pure__, 0, False)))  #322 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_20], Consumer[_coconut_typevar_C_0, _coconut_typevar_B_8]]) -> Consumer[_coconut_typevar_C_0, _coconut_typevar_B_8]:  #324 (line in Coconut source)
        return Consumer(self.runConsumer.__bind__(_coconut_lambda_partial(either,  #325 (line in Coconut source)
            lambda step: IO(lambda: Left(_coconut_base_compose(step, (_coconut.operator.methodcaller("__bind__", func), 0, False)))),  #326 (line in Coconut source)
            lambda x: ((_asConsumer)(func(x))).runConsumer)))  #327 (line in Coconut source)


    def __repr__(self) -> str:  #330 (line in Coconut source)
        return "<Consumer>"  #330 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConsumer',))  #330 (line in Coconut source)

_nullConsumer: Consumer[T.Any, Unit] = Consumer(IO(lambda: Right(())))  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _asConsumer(m: T.Any) -> Consumer[T.Any, T.Any]:  #336 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullConsumer)  #336 (line in Coconut source)


#: await :: Consumer r (Maybe r)
#: -- the next value that's written, or nothing at the end
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asConsumer)  #336 (line in Coconut source)


await_: Consumer[T.Any, Maybe[T.Any]] = Consumer(IO(lambda: Left(Consumer.__pure__)))  #341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #341 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #344 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def fromConsumer(consumer: Consumer[_coconut_typevar_C_1, T.Any]) -> IO[OutputStream[_coconut_typevar_C_1]]:  #344 (line in Coconut source)
    """
    fromConsumer :: Consumer r a -> IO (OutputStream r)
    -- which ignores what's written after consumer is done
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(_asConsumer(consumer)).__bind__)(lambda ref: makeOutputStream(lambda x: (  #349 (line in Coconut source)
        readIORef(ref).__bind__(  #350 (line in Coconut source)
            lambda current: current.runConsumer.__bind__(_coconut_lambda_partial(either,  #351 (line in Coconut source)
                lambda step: step(x).runConsumer.__bind__(  #352 (line in Coconut source)
                    lambda result: writeIORef(ref, Consumer(IO(lambda: result)))),  #353 (line in Coconut source)
                lambda _: writeIORef(ref, current)))))))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromConsumer)  #344 (line in Coconut source)


__all__ = [  #361 (line in Coconut source)
    "InputStream",  #362 (line in Coconut source)
    "OutputStream",  #363 (line in Coconut source)
    "StreamPair",  #364 (line in Coconut source)
    "read",  #365 (line in Coconut source)
    "unRead",  #366 (line in Coconut source)
    "peek",  #367 (line in Coconut source)
    "write",  #368 (line in Coconut source)
    "writeTo",  #369 (line in Coconut source)
    "atEOF",  #370 (line in Coconut source)
    "makeInputStream",  #371 (line in Coconut source)
    "makeOutputStream",  #372 (line in Coconut source)
    "appendInputStream",  #373 (line in Coconut source)
    "concatInputStreams",  #374 (line in Coconut source)
    "connect",  #375 (line in Coconut source)
    "connectTo",  #376 (line in Coconut source)
    "supply",  #377 (line in Coconut source)
    "supplyTo",  #378 (line in Coconut source)
    "lockingInputStream",  #379 (line in Coconut source)
    "lockingOutputStream",  #380 (line in Coconut source)
    "nullInput",  #381 (line in Coconut source)
    "nullOutput",  #382 (line in Coconut source)
    "Generator",  #383 (line in Coconut source)
    "fromGenerator",  #384 (line in Coconut source)
    "yield_",  #385 (line in Coconut source)
    "Consumer",  #386 (line in Coconut source)
    "fromConsumer",  #387 (line in Coconut source)
    "await_"]  #388 (line in Coconut source)
