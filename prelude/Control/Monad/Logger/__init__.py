#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x50de7d6a

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Control/Monad/Logger/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Logger (the monad-logger package): a class of monads that can
log messages, and transformers that say where the messages go.

    @do
    async def work(n: int) -> LoggingT[IO, int]:
        await logInfo(f"working on {n}")
        await logDebugSH({"n": n})
        return pure(n * 2)

    runStderrLoggingT(work(5))
    # [Info] working on 5 @(app.main /home/me/app/main.coco:9)
    # [Debug] fromList [("n",5)] @(app.main /home/me/app/main.coco:10)

    # only from warnings up, and with the source of each message
    runStdoutLoggingT(filterLogger((source, level) => level >= LevelWarn(), work(5)))

logInfo and the like say where they were called; logInfoN and the like
don't. The ones that end in S take a source, such as the name of a part of
the program, and the ones that end in SH show any value.

A LoggingT can be anywhere in a stack of transformers. LogStr is str.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #25 (line in Coconut source)

from prelude.base.classes import ByType  #27 (line in Coconut source)
from prelude.base.classes import Monadic  #27 (line in Coconut source)
from prelude.base.classes import asActionOf  #27 (line in Coconut source)
from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import liftIO  #27 (line in Coconut source)
from prelude.base.classes import noInstance  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.classes import seqM  #27 (line in Coconut source)
from prelude.base.deriving import deriving  #30 (line in Coconut source)
from prelude.base.deriving import Ord  #30 (line in Coconut source)
from prelude.base.deriving import Read  #30 (line in Coconut source)
from prelude.base.instances import defines  #31 (line in Coconut source)
from prelude.base.instances import method  #31 (line in Coconut source)
from prelude.base.io import IO  #32 (line in Coconut source)
from prelude.base.show import show  #33 (line in Coconut source)
from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import Maybe  #34 (line in Coconut source)
from prelude.base.types import Unit  #34 (line in Coconut source)
from prelude.base.types import maybe  #34 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #35 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #35 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import TBChan  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import isFullTBChan  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import newTBChanIO  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import tryReadTBChan  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import writeTBChan  #36 (line in Coconut source)
from prelude.Control.Exception import bracket  #39 (line in Coconut source)
from prelude.Control.Monad import forever  #40 (line in Coconut source)
from prelude.Control.Monad import when  #40 (line in Coconut source)
from prelude.Control.Monad.Catch import onException  #41 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #42 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #45 (line in Coconut source)
from prelude.Data.DList import DList  #46 (line in Coconut source)
from prelude.Data.DList import singleton  #46 (line in Coconut source)
from prelude.Data.DList import toList  #46 (line in Coconut source)
from prelude.GHC.Stack import CallStack  #47 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #47 (line in Coconut source)
from prelude.GHC.Stack import _called_from  #47 (line in Coconut source)
from prelude.System.IO import AppendMode  #48 (line in Coconut source)
from prelude.System.IO import Handle  #48 (line in Coconut source)
from prelude.System.IO import LineBuffering  #48 (line in Coconut source)
from prelude.System.IO import hClose  #48 (line in Coconut source)
from prelude.System.IO import hPutStr  #48 (line in Coconut source)
from prelude.System.IO import hSetBuffering  #48 (line in Coconut source)
from prelude.System.IO import openFile  #48 (line in Coconut source)
from prelude.System.IO import stderr  #48 (line in Coconut source)
from prelude.System.IO import stdout  #48 (line in Coconut source)


# Messages:


@deriving(Ord, Read)  #64 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LogLevel'))  #65 (line in Coconut source)
class _coconut_union_LogLevel(_coconut.union_base):  #65 (line in Coconut source)
    """
    data LogLevel = LevelDebug | LevelInfo | LevelWarn | LevelError | LevelOther Text
    """  #68 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LevelDebug], _coconut.typing.Type[LevelInfo], _coconut.typing.Type[LevelWarn], _coconut.typing.Type[LevelError], _coconut.typing.Type[LevelOther]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LogLevel]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('LevelDebug', 'LevelInfo', 'LevelWarn', 'LevelError', 'LevelOther')  #65 (line in Coconut source)
class LevelDebug(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelDebug", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

class LevelInfo(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelInfo", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class LevelWarn(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelWarn", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

class LevelError(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelError", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class LevelOther(_coconut_union_LogLevel, _coconut.typing.NamedTuple("LevelOther", [("name", 'str')]), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('name',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        name: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #73 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    LogLevel = LevelDebug | LevelInfo | LevelWarn | LevelError | LevelOther  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_LogLevel.__union_variants__ = (LevelDebug, LevelInfo, LevelWarn, LevelError, LevelOther)  #65 (line in Coconut source)
    _coconut_union_LogLevel.__union__ = _coconut_union_LogLevel  #65 (line in Coconut source)
    LogLevel = _coconut_union_LogLevel  #65 (line in Coconut source)

if TYPE_CHECKING:  #76 (line in Coconut source)
    LogSource = _coconut.TypeAliasType("LogSource", 'str')  # type: _coconut.typing.TypeAlias  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    LogSource = _coconut_type_alias('LogSource', 'str', _coconut.globals())  #76 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    LogStr = _coconut.TypeAliasType("LogStr", 'str')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    LogStr = _coconut_type_alias('LogStr', 'str', _coconut.globals())  #77 (line in Coconut source)


#: -- where a message was logged (Haskell's Loc also has a package and columns)
Loc = SrcLoc  #80 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    LogLine = _coconut.TypeAliasType("LogLine", '(_coconut.typing.Tuple[SrcLoc, LogSource, LogLevel, LogStr])')  # type: _coconut.typing.TypeAlias  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    LogLine = _coconut_type_alias('LogLine', '(_coconut.typing.Tuple[SrcLoc, LogSource, LogLevel, LogStr])', _coconut.globals())  #81 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    LogFunc = _coconut.TypeAliasType("LogFunc", '_coconut.typing.Callable[[SrcLoc, LogSource, LogLevel, LogStr], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    LogFunc = _coconut_type_alias('LogFunc', '_coconut.typing.Callable[[SrcLoc, LogSource, LogLevel, LogStr], IO[Unit]]', _coconut.globals())  #82 (line in Coconut source)


#: defaultLoc :: Loc
#: -- the location of a message that doesn't say where it's from
defaultLoc = SrcLoc("<unknown>", "<unknown>", 0)  #86 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def toLogStr(msg: T.Any) -> str:  #89 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- overridden by the __toLogStr__ method
    """  #89 (line in Coconut source)

        _coconut_case_msg_0 = msg  #95 (line in Coconut source)
        if (defines)(_coconut_case_msg_0, "__toLogStr__"):  #95 (line in Coconut source)
            return method(_coconut_case_msg_0, "__toLogStr__")()  #95 (line in Coconut source)
        if _coconut.isinstance(msg, str):  #96 (line in Coconut source)
            _coconut_case_msg_1 = _coconut_sentinel  #96 (line in Coconut source)
            return str(_coconut_case_msg_1)  #96 (line in Coconut source)
        _coconut_case_item_0 = msg  #97 (line in Coconut source)
        if _coconut.bool():  #97 (line in Coconut source)
            _coconut_case_msg_2 = _coconut_sentinel  #97 (line in Coconut source)
            return _coconut_case_msg_2.decode(errors="replace")  #97 (line in Coconut source)
        _coconut_case_item_1 = msg  #98 (line in Coconut source)
        if _coconut.bool():  #98 (line in Coconut source)
            _coconut_case_msg_3 = _coconut_sentinel  #98 (line in Coconut source)
            return show(_coconut_case_msg_3)  #98 (line in Coconut source)
        _coconut_case_msg_4 = _coconut_sentinel  #99 (line in Coconut source)
        return noInstance("ToLogStr", _coconut_case_msg_4)  #99 (line in Coconut source)


else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('0 msg', {"msg": 'T.Any', "return": 'str'})  #93 (line in Coconut source)
    def toLogStr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- overridden by the __toLogStr__ method
    """  #89 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #95 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_0  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #95 (line in Coconut source)
                if (defines)(msg, "__toLogStr__"):  #95 (line in Coconut source)

                    return _coconut_tail_call_of(method(msg, "__toLogStr__"))()  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_0 = False  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #96 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #96 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_1  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #96 (line in Coconut source)

                return str(msg)  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #97 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (bytes, bytearray)):  #97 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_2  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #97 (line in Coconut source)

                return _coconut_tail_call_of(msg.decode)(errors="replace")  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #98 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, float)):  #98 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_3  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #98 (line in Coconut source)

                return _coconut_tail_call_of(show)(msg)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #99 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_4  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #99 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToLogStr", msg)  #99 (line in Coconut source)



        if _coconut_match_check_0 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLogStr:', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




@_coconut_tco  #102 (line in Coconut source)
def fromLogStr(msg: LogStr) -> bytes:  #102 (line in Coconut source)
    """
    fromLogStr :: LogStr -> ByteString
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(msg.encode)()  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLogStr)  #102 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    def _level_name(level: LogLevel) -> str:  #109 (line in Coconut source)

        if _coconut.isinstance(level, LevelOther):  #111 (line in Coconut source)
            name = level.name  #111 (line in Coconut source)
            return name  #111 (line in Coconut source)
        return type(level).__name__[len("Level"):]  #112 (line in Coconut source)


else:  #109 (line in Coconut source)
    @_coconut_match_params('0 level', {"level": 'LogLevel', "return": 'str'})  #109 (line in Coconut source)
    def _level_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, LevelOther):  #111 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, LevelOther, 'LevelOther', 1)  #111 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                name = _coconut_match_set_name_name  #111 (line in Coconut source)

                return name  #111 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #112 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_7  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                level = _coconut_match_set_name_level  #112 (line in Coconut source)

                return type(level).__name__[len("Level"):]  #112 (line in Coconut source)



        if _coconut_match_check_1 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level_name:', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




def defaultLogStr(  #115 (line in Coconut source)
    loc: SrcLoc,  #116 (line in Coconut source)
    source: LogSource,  #117 (line in Coconut source)
    level: LogLevel,  #118 (line in Coconut source)
    msg: LogStr  #119 (line in Coconut source)
    ) -> LogStr:  #120 (line in Coconut source)
    """
    defaultLogStr :: Loc -> LogSource -> LogLevel -> LogStr -> LogStr
    -- "[Info#source] message @(module file:line)" and a newline
    """  #124 (line in Coconut source)
    _coconut_where_origin_0 = "#" + source if source else ""  #126 (line in Coconut source)
    _coconut_where_place_0 = (  #127 (line in Coconut source)
        ""  #128 (line in Coconut source)
        if loc == defaultLoc  #129 (line in Coconut source)
        else f" @({loc.srcLocModule} {loc.srcLocFile}:{loc.srcLocStartLine})")  #130 (line in Coconut source)


    return f"[{_level_name(level)}{_coconut_where_origin_0}] {msg}{_coconut_where_place_0}\n"  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLogStr)  #115 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def defaultOutput(  #134 (line in Coconut source)
    h: Handle,  #135 (line in Coconut source)
    loc: SrcLoc,  #136 (line in Coconut source)
    source: LogSource,  #137 (line in Coconut source)
    level: LogLevel,  #138 (line in Coconut source)
    msg: LogStr  #139 (line in Coconut source)
    ) -> IO[Unit]:  #140 (line in Coconut source)
    """
    defaultOutput :: Handle -> Loc -> LogSource -> LogLevel -> LogStr -> IO ()
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, defaultLogStr(loc, source, level, msg))  #144 (line in Coconut source)


# The classes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOutput)  #134 (line in Coconut source)


class MonadLogger(T.Protocol):  #150 (line in Coconut source)
    """
    class Monad m => MonadLogger m where
        monadLoggerLog :: ToLogStr msg => Loc -> LogSource -> LogLevel -> msg -> m ()
    -- a transformer without the method logs in its inner monad
    """  #155 (line in Coconut source)
    @staticmethod  #156 (line in Coconut source)
    def __monadLoggerLog__(  #157 (line in Coconut source)
        loc: SrcLoc,  #158 (line in Coconut source)
        source: LogSource,  #159 (line in Coconut source)
        level: LogLevel,  #160 (line in Coconut source)
        msg: LogStr, /  #161 (line in Coconut source)
        ) -> T.Any:  #163 (line in Coconut source)
        ...  #157 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #157 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #157 (line in Coconut source)

class MonadLoggerIO(MonadLogger, T.Protocol):  #166 (line in Coconut source)
    """
    class (MonadLogger m, MonadIO m) => MonadLoggerIO m where
        askLoggerIO :: m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
    """  #170 (line in Coconut source)
    @staticmethod  #171 (line in Coconut source)
    def __askLoggerIO__() -> T.Any:  #172 (line in Coconut source)
        ...  #172 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #172 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #172 (line in Coconut source)

if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _log_at(line: LogLine, example: T.Any) -> T.Any:  #175 (line in Coconut source)

        _coconut_case_example_0 = example  #177 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__monadLoggerLog__"):  #179 (line in Coconut source)
            return method(_coconut_case_example_0, "__monadLoggerLog__")(*line)  #180 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #181 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #181 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #181 (line in Coconut source)
                monadLoggerLog(*line))  #182 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #184 (line in Coconut source)
        return noInstance("MonadLogger", _coconut_case_example_2)  #184 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 line, example', {"line": 'LogLine', "example": 'T.Any', "return": 'T.Any'})  #176 (line in Coconut source)
    def _log_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_2:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #177 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #177 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_8  #177 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_9  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                line = _coconut_match_set_name_line  #177 (line in Coconut source)
                example = _coconut_match_set_name_example  #177 (line in Coconut source)
                if (defines)(example, "__monadLoggerLog__"):  #179 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__monadLoggerLog__"))(*line)  #180 (line in Coconut source)
                else:  #179 (line in Coconut source)
                    _coconut_match_check_2 = False  #177 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #181 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #181 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_10  #181 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_11  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)
                line = _coconut_match_set_name_line  #181 (line in Coconut source)
                example = _coconut_match_set_name_example  #181 (line in Coconut source)
                if (defines)(example, "__lift__"):  #181 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #181 (line in Coconut source)
                        monadLoggerLog(*line))  #182 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_2 = False  #181 (line in Coconut source)

        if not _coconut_match_check_2:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #184 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_12  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                example = _coconut_match_set_name_example  #184 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLogger", example)  #184 (line in Coconut source)



        if _coconut_match_check_2 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_at:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




@_coconut_tco  #187 (line in Coconut source)
def monadLoggerLog(  #187 (line in Coconut source)
    loc: SrcLoc,  #188 (line in Coconut source)
    source: LogSource,  #189 (line in Coconut source)
    level: LogLevel,  #190 (line in Coconut source)
    msg: T.Any  #191 (line in Coconut source)
    ) -> T.Any:  #192 (line in Coconut source)
    """
    monadLoggerLog :: (MonadLogger m, ToLogStr msg) => Loc -> LogSource -> LogLevel -> msg -> m ()
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("monadLoggerLog", _coconut_partial(_log_at, (loc, source, level, toLogStr(msg))))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadLoggerLog)  #187 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _ask_logger_at(example: T.Any) -> T.Any:  #199 (line in Coconut source)

        _coconut_case_example_3 = example  #201 (line in Coconut source)
        if (defines)(_coconut_case_example_3, "__askLoggerIO__"):  #202 (line in Coconut source)
            return method(_coconut_case_example_3, "__askLoggerIO__")()  #203 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #204 (line in Coconut source)
        if (defines)(_coconut_case_example_4, "__lift__"):  #204 (line in Coconut source)
            return method(_coconut_case_example_4, "__lift__")(  #204 (line in Coconut source)
                askLoggerIO)  #205 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #207 (line in Coconut source)
        return noInstance("MonadLoggerIO", _coconut_case_example_5)  #207 (line in Coconut source)


#: askLoggerIO :: MonadLoggerIO m => m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
#: -- how messages are logged here, for logging from IO (or another thread)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #200 (line in Coconut source)
    def _ask_logger_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_3:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #201 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_3 = True  #201 (line in Coconut source)
            if _coconut_match_check_3:  #201 (line in Coconut source)
                example = _coconut_match_set_name_example  #201 (line in Coconut source)
                if (defines)(example, "__askLoggerIO__"):  #202 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__askLoggerIO__"))()  #203 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_3 = False  #201 (line in Coconut source)

        if not _coconut_match_check_3:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #204 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_14  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_3 = True  #204 (line in Coconut source)
            if _coconut_match_check_3:  #204 (line in Coconut source)
                example = _coconut_match_set_name_example  #204 (line in Coconut source)
                if (defines)(example, "__lift__"):  #204 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #204 (line in Coconut source)
                        askLoggerIO)  #205 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_3 = False  #204 (line in Coconut source)

        if not _coconut_match_check_3:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #207 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_15  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_3 = True  #207 (line in Coconut source)
            if _coconut_match_check_3:  #207 (line in Coconut source)
                example = _coconut_match_set_name_example  #207 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLoggerIO", example)  #207 (line in Coconut source)





        if _coconut_match_check_3 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ask_logger_at:', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




askLoggerIO: T.Any = ByType("askLoggerIO", _ask_logger_at)  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)


# LoggingT:


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #226 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #232 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #242 (line in Coconut source)
if TYPE_CHECKING:  #218 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.typing.Tuple['ReaderT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #218 (line in Coconut source)
        __match_args__ = ('reader',)  #218 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT') -> 'LoggingT[_coconut.typing.Any, _coconut.typing.Any]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def reader(self) -> 'ReaderT':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.typing.NamedTuple("LoggingT", [("reader", 'ReaderT')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #218 (line in Coconut source)
        __slots__ = ()  #218 (line in Coconut source)
class LoggingT(_coconut_data_fields_LoggingT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #218 (line in Coconut source)
    """
    newtype LoggingT m a = LoggingT { runLoggingT :: (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a }
    -- a Monad, MonadTrans, MonadIO, MonadUnliftIO, and Alternative; get, ask,
    --  catch, etc. work in it if they do in m (loggingT makes one from a
    --  function)
    """  #224 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('reader',)  #218 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #218 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #218 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        reader: ReaderT  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)

    @staticmethod  #225 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> LoggingT[T.Any, _coconut_typevar_B_0]:  #226 (line in Coconut source)
        return LoggingT(ReaderT.__pure__(x))  #226 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #228 (line in Coconut source)
        return LoggingT(  #228 (line in Coconut source)
            self.reader.__fmap__(func))  #229 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #232 (line in Coconut source)
        return LoggingT(  #232 (line in Coconut source)
            self.reader.__bind__(lambda x: asLoggingT(func(x)).reader))  #233 (line in Coconut source)


    @staticmethod  #236 (line in Coconut source)
    def __fail__(msg: str) -> LoggingT:  #237 (line in Coconut source)
        return LoggingT(ReaderT.__fail__(msg))  #237 (line in Coconut source)


    @staticmethod  #239 (line in Coconut source)
    def __empty__() -> LoggingT:  #240 (line in Coconut source)
        return LoggingT(ReaderT.__empty__())  #240 (line in Coconut source)


    def __alt__(self, other: LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> LoggingT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #242 (line in Coconut source)
        return LoggingT(  #242 (line in Coconut source)
            self.reader.__alt__(other.reader))  #243 (line in Coconut source)


    @staticmethod  #246 (line in Coconut source)
    def __lift__(m: T.Any) -> LoggingT:  #247 (line in Coconut source)
        return LoggingT(ReaderT.__lift__(m))  #247 (line in Coconut source)


    @staticmethod  #249 (line in Coconut source)
    def __liftIO__(io: T.Any) -> LoggingT:  #250 (line in Coconut source)
        return LoggingT(ReaderT.__liftIO__(io))  #250 (line in Coconut source)


    @staticmethod  #252 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def __monadLoggerLog__(  #253 (line in Coconut source)
        loc: SrcLoc,  #254 (line in Coconut source)
        source: LogSource,  #255 (line in Coconut source)
        level: LogLevel,  #256 (line in Coconut source)
        msg: LogStr  #257 (line in Coconut source)
        ) -> LoggingT:  #258 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(lambda logger: liftIO(logger(loc, source, level, msg)))  #259 (line in Coconut source)


    @staticmethod  #261 (line in Coconut source)
    @_coconut_tco  #262 (line in Coconut source)
    def __askLoggerIO__() -> LoggingT:  #262 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(pure)  #262 (line in Coconut source)


    @staticmethod  #264 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def __controlT__(func: T.Any) -> LoggingT:  #265 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(  #265 (line in Coconut source)
            lambda logger: func(_coconut_complex_partial(runLoggingT, {1: logger}, 2, ())))  #266 (line in Coconut source)


    @staticmethod  #269 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #270 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #270 (line in Coconut source)


    @staticmethod  #272 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def __withRunInIO__(inner: T.Any) -> LoggingT:  #273 (line in Coconut source)
        return _coconut_tail_call_of(LoggingT.__controlT__)(lambda run: withRunInIO(lambda run_io: inner(_coconut_base_compose(run, (run_io, 0, False)))))  #274 (line in Coconut source)


    @_coconut_tco  #276 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> LoggingT:  #276 (line in Coconut source)
        return _coconut_tail_call_of(mapLoggingT)(nat, self)  #276 (line in Coconut source)


    def __repr__(self) -> str:  #278 (line in Coconut source)
        return "<LoggingT>"  #278 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #278 (line in Coconut source)

_nullLoggingT: LoggingT = LoggingT.__pure__(None)  #281 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def asLoggingT(m: T.Any) -> LoggingT:  #284 (line in Coconut source)
    """
    asLoggingT :: LoggingT m a -> LoggingT m a
    -- resolves placeholders like pure(x), lift(m), and logInfo(msg) to LoggingT
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullLoggingT)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLoggingT)  #284 (line in Coconut source)


def loggingT(func: _coconut.typing.Callable[[LogFunc], T.Any]) -> LoggingT:  #292 (line in Coconut source)
    """
    LoggingT :: ((Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a) -> LoggingT m a
    """  #295 (line in Coconut source)
    return LoggingT(ReaderT(func))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loggingT)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def runLoggingT(m: T.Any, logger: LogFunc) -> T.Any:  #299 (line in Coconut source)
    """
    runLoggingT :: LoggingT m a -> (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a
    -- logger logs each message
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asLoggingT(m).reader, logger)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLoggingT)  #299 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def mapLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> LoggingT:  #307 (line in Coconut source)
    """
    mapLoggingT :: (m a -> n b) -> LoggingT m a -> LoggingT n b
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: func(runLoggingT(m, logger)))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapLoggingT)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def filterLogger(pred: _coconut.typing.Callable[[LogSource, LogLevel], bool], m: T.Any) -> LoggingT:  #314 (line in Coconut source)
    """
    filterLogger :: (LogSource -> LogLevel -> Bool) -> LoggingT m a -> LoggingT m a
    -- only logs the messages whose source and level satisfy pred
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: runLoggingT(  #319 (line in Coconut source)
        m,  #320 (line in Coconut source)
        lambda loc, source, level, msg: when(  #321 (line in Coconut source)
            pred(source, level), logger(loc, source, level, msg))))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterLogger)  #314 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def runStderrLoggingT(m: T.Any) -> T.Any:  #327 (line in Coconut source)
    """
    runStderrLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stderr))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStderrLoggingT)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def runStdoutLoggingT(m: T.Any) -> T.Any:  #334 (line in Coconut source)
    """
    runStdoutLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stdout))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStdoutLoggingT)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def runFileLoggingT(path: str, m: T.Any) -> T.Any:  #341 (line in Coconut source)
    """
    runFileLoggingT :: MonadBaseControl IO m => FilePath -> LoggingT m a -> m a
    -- appends to a file
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: bracket(  #346 (line in Coconut source)
        openFile(path, AppendMode()),  #347 (line in Coconut source)
        hClose,  #348 (line in Coconut source)
        lambda h: (seqM)(hSetBuffering(h, LineBuffering()), run(  #349 (line in Coconut source)
            runLoggingT(m, _coconut_partial(defaultOutput, h))))))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFileLoggingT)  #341 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def runChanLoggingT(chan: Chan[LogLine], m: T.Any) -> T.Any:  #355 (line in Coconut source)
    """
    runChanLoggingT :: MonadIO m => Chan LogLine -> LoggingT m a -> m a
    -- writes the messages to a channel, for unChanLoggingT to log in another
    --  thread
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, lambda *line: writeChan(chan, line))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runChanLoggingT)  #355 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def unChanLoggingT(chan: Chan[LogLine]) -> T.Any:  #364 (line in Coconut source)
    """
    unChanLoggingT :: (MonadLogger m, MonadIO m) => Chan LogLine -> m void
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(forever)((bind)(liftIO(readChan(chan)), (lambda line: monadLoggerLog(*line))))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unChanLoggingT)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def withChannelLogger(size: int, m: T.Any) -> LoggingT:  #371 (line in Coconut source)
    """
    withChannelLogger :: (MonadBaseControl IO m, MonadIO m) => Int -> LoggingT m a -> LoggingT m a
    -- keeps the last size messages, and only logs them if m throws an
    --  exception
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: (bind)(liftIO(newTBChanIO(size)),  #377 (line in Coconut source)
        (lambda chan:  #378 (line in Coconut source)
        (onException)(  #380 (line in Coconut source)
        runLoggingT(  #378 (line in Coconut source)
            m, lambda *line: _keep_last(chan, logger(*line))),  #379 (line in Coconut source)
        liftIO(_dump(chan))))))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withChannelLogger)  #371 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _keep_last(chan: TBChan[T.Any], action: IO[T.Any]) -> IO[Unit]:  #384 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #385 (line in Coconut source)
        (seqM)(  #387 (line in Coconut source)
        ((bind)(isFullTBChan(chan), (lambda is_full: when(is_full, tryReadTBChan(chan))))),  #386 (line in Coconut source)
        writeTBChan(chan, action)))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_last)  #384 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _dump(chan: TBChan[IO[T.Any]]) -> IO[Unit]:  #391 (line in Coconut source)
    """Runs the actions that are in chan."""  #392 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(tryReadTBChan(chan)), _coconut_lambda_partial(maybe,  #393 (line in Coconut source)
        IO.__pure__(()), lambda action: (seqM)(action, _dump(chan))))  #394 (line in Coconut source)


# NoLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dump)  #391 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #407 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #409 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #413 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #423 (line in Coconut source)
if TYPE_CHECKING:  #401 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.Tuple['LoggingT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #401 (line in Coconut source)
        __match_args__ = ('logging',)  #401 (line in Coconut source)
        def __new__(cls, logging: 'LoggingT') -> 'NoLoggingT[_coconut.typing.Any, _coconut.typing.Any]':  #401 (line in Coconut source)
            raise _coconut.NotImplementedError()  #401 (line in Coconut source)
        @_coconut.property  #401 (line in Coconut source)
        def logging(self) -> 'LoggingT':  #401 (line in Coconut source)
            raise _coconut.NotImplementedError()  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.NamedTuple("NoLoggingT", [("logging", 'LoggingT')]), _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #401 (line in Coconut source)
        __slots__ = ()  #401 (line in Coconut source)
class NoLoggingT(_coconut_data_fields_NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #401 (line in Coconut source)
    """
    newtype NoLoggingT m a = NoLoggingT { runNoLoggingT :: m a }
    -- throws messages away
    """  #405 (line in Coconut source)
    __slots__ = ()  #401 (line in Coconut source)
    _coconut_is_data = True  #401 (line in Coconut source)
    __match_args__ = ('logging',)  #401 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #401 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #401 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #401 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #401 (line in Coconut source)
    def __eq__(self, other):  #401 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #401 (line in Coconut source)
    def __hash__(self):  #401 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #401 (line in Coconut source)
    if not TYPE_CHECKING:  #401 (line in Coconut source)
        logging: LoggingT  #401 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #401 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #401 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #401 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #401 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logging,) = _coconut.data_field_getters(1)  #401 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #401 (line in Coconut source)

    @staticmethod  #406 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_4) -> NoLoggingT[T.Any, _coconut_typevar_B_4]:  #407 (line in Coconut source)
        return NoLoggingT(LoggingT.__pure__(x))  #407 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_5]) -> NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_5]:  #409 (line in Coconut source)
        return NoLoggingT(  #409 (line in Coconut source)
            self.logging.__fmap__(func))  #410 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_6]]) -> NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_6]:  #413 (line in Coconut source)
        return NoLoggingT(  #413 (line in Coconut source)
            self.logging.__bind__(lambda x: asNoLoggingT(func(x)).logging))  #414 (line in Coconut source)


    @staticmethod  #417 (line in Coconut source)
    def __fail__(msg: str) -> NoLoggingT:  #418 (line in Coconut source)
        return NoLoggingT(LoggingT.__fail__(msg))  #418 (line in Coconut source)


    @staticmethod  #420 (line in Coconut source)
    def __empty__() -> NoLoggingT:  #421 (line in Coconut source)
        return NoLoggingT(LoggingT.__empty__())  #421 (line in Coconut source)


    def __alt__(self, other: NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_7]) -> NoLoggingT[_coconut_typevar_M_1, _coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_7]]:  #423 (line in Coconut source)
        return NoLoggingT(  #423 (line in Coconut source)
            self.logging.__alt__(other.logging))  #424 (line in Coconut source)


    @staticmethod  #427 (line in Coconut source)
    @_coconut_tco  #428 (line in Coconut source)
    def __lift__(m: T.Any) -> NoLoggingT:  #428 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(m)  #428 (line in Coconut source)


    @staticmethod  #430 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    def __liftIO__(io: T.Any) -> NoLoggingT:  #431 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(liftIO(io))  #431 (line in Coconut source)


    @staticmethod  #433 (line in Coconut source)
    @_coconut_tco  #434 (line in Coconut source)
    def __monadLoggerLog__(  #434 (line in Coconut source)
        loc: SrcLoc,  #435 (line in Coconut source)
        source: LogSource,  #436 (line in Coconut source)
        level: LogLevel,  #437 (line in Coconut source)
        msg: LogStr  #438 (line in Coconut source)
        ) -> NoLoggingT:  #439 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(()))  #440 (line in Coconut source)


    @staticmethod  #442 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    def __askLoggerIO__() -> NoLoggingT:  #443 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(_no_logger))  #443 (line in Coconut source)


    @staticmethod  #445 (line in Coconut source)
    @_coconut_tco  #446 (line in Coconut source)
    def __controlT__(func: T.Any) -> NoLoggingT:  #446 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(func(runNoLoggingT))  #446 (line in Coconut source)


    @staticmethod  #448 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #449 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #449 (line in Coconut source)


    @staticmethod  #451 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    def __withRunInIO__(inner: T.Any) -> NoLoggingT:  #452 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(withRunInIO(lambda run_io: inner(_coconut_base_compose(runNoLoggingT, (run_io, 0, False)))))  #453 (line in Coconut source)


    @_coconut_tco  #455 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> NoLoggingT:  #455 (line in Coconut source)
        return _coconut_tail_call_of(mapNoLoggingT)(nat, self)  #455 (line in Coconut source)


    def __repr__(self) -> str:  #457 (line in Coconut source)
        return "<NoLoggingT>"  #457 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logging',))  #457 (line in Coconut source)

_nullNoLoggingT: NoLoggingT = NoLoggingT.__pure__(None)  #460 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #460 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def _no_logger(  #463 (line in Coconut source)
    loc: SrcLoc,  #464 (line in Coconut source)
    source: LogSource,  #465 (line in Coconut source)
    level: LogLevel,  #466 (line in Coconut source)
    msg: LogStr  #467 (line in Coconut source)
    ) -> IO[Unit]:  #468 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_logger)  #463 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def asNoLoggingT(m: T.Any) -> NoLoggingT:  #471 (line in Coconut source)
    """
    asNoLoggingT :: NoLoggingT m a -> NoLoggingT m a
    """  #474 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullNoLoggingT)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asNoLoggingT)  #471 (line in Coconut source)


def noLoggingT(m: T.Any) -> NoLoggingT:  #478 (line in Coconut source)
    """
    NoLoggingT :: m a -> NoLoggingT m a
    """  #481 (line in Coconut source)
    return NoLoggingT(LoggingT.__lift__(m))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLoggingT)  #478 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def runNoLoggingT(m: T.Any) -> T.Any:  #485 (line in Coconut source)
    """
    runNoLoggingT :: NoLoggingT m a -> m a
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(asNoLoggingT(m).logging, _no_logger)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNoLoggingT)  #485 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def mapNoLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> NoLoggingT:  #492 (line in Coconut source)
    """
    mapNoLoggingT :: (m a -> n b) -> NoLoggingT m a -> NoLoggingT n b
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(noLoggingT)(func(runNoLoggingT(m)))  #496 (line in Coconut source)


# WriterLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapNoLoggingT)  #492 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #502 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #502 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #508 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #512 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #516 (line in Coconut source)
if TYPE_CHECKING:  #502 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.typing.Tuple['WriterT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #502 (line in Coconut source)
        __match_args__ = ('writer',)  #502 (line in Coconut source)
        def __new__(cls, writer: 'WriterT') -> 'WriterLoggingT[_coconut.typing.Any, _coconut.typing.Any]':  #502 (line in Coconut source)
            raise _coconut.NotImplementedError()  #502 (line in Coconut source)
        @_coconut.property  #502 (line in Coconut source)
        def writer(self) -> 'WriterT':  #502 (line in Coconut source)
            raise _coconut.NotImplementedError()  #502 (line in Coconut source)
else:  #502 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.typing.NamedTuple("WriterLoggingT", [("writer", 'WriterT')]), _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #502 (line in Coconut source)
        __slots__ = ()  #502 (line in Coconut source)
class WriterLoggingT(_coconut_data_fields_WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #502 (line in Coconut source)
    """
    newtype WriterLoggingT m a = WriterLoggingT { unWriterLoggingT :: m (a, DList LogLine) }
    -- collects messages, for a program with no IO, or a test
    """  #506 (line in Coconut source)
    __slots__ = ()  #502 (line in Coconut source)
    _coconut_is_data = True  #502 (line in Coconut source)
    __match_args__ = ('writer',)  #502 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #502 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #502 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #502 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #502 (line in Coconut source)
    def __eq__(self, other):  #502 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #502 (line in Coconut source)
    def __hash__(self):  #502 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #502 (line in Coconut source)
    if not TYPE_CHECKING:  #502 (line in Coconut source)
        writer: WriterT  #502 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #502 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #502 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #502 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #502 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (writer,) = _coconut.data_field_getters(1)  #502 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #502 (line in Coconut source)

    @staticmethod  #507 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_8) -> WriterLoggingT[T.Any, _coconut_typevar_B_8]:  #508 (line in Coconut source)
        return WriterLoggingT(  #508 (line in Coconut source)
            WriterT.__pure__(x))  #509 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_9]) -> WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_B_9]:  #512 (line in Coconut source)
        return WriterLoggingT(  #512 (line in Coconut source)
            self.writer.__fmap__(func))  #513 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_B_10]]) -> WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_B_10]:  #516 (line in Coconut source)
        return WriterLoggingT(  #516 (line in Coconut source)
            self.writer.__bind__(lambda x: asWriterLoggingT(func(x)).writer))  #517 (line in Coconut source)


    @staticmethod  #520 (line in Coconut source)
    def __fail__(msg: str) -> WriterLoggingT:  #521 (line in Coconut source)
        return WriterLoggingT(WriterT.__fail__(msg))  #521 (line in Coconut source)


    @staticmethod  #523 (line in Coconut source)
    def __lift__(m: T.Any) -> WriterLoggingT:  #524 (line in Coconut source)
        return WriterLoggingT(WriterT.__lift__(m))  #524 (line in Coconut source)


    @staticmethod  #526 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WriterLoggingT:  #527 (line in Coconut source)
        return WriterLoggingT(WriterT.__liftIO__(io))  #527 (line in Coconut source)


    @staticmethod  #529 (line in Coconut source)
    def __monadLoggerLog__(  #530 (line in Coconut source)
        loc: SrcLoc,  #531 (line in Coconut source)
        source: LogSource,  #532 (line in Coconut source)
        level: LogLevel,  #533 (line in Coconut source)
        msg: LogStr  #534 (line in Coconut source)
        ) -> WriterLoggingT:  #535 (line in Coconut source)
        return WriterLoggingT(WriterT.__writer__(((), singleton((loc, source, level, msg)))))  #536 (line in Coconut source)


    @staticmethod  #538 (line in Coconut source)
    def __controlT__(func: T.Any) -> WriterLoggingT:  #539 (line in Coconut source)
        return WriterLoggingT(  #539 (line in Coconut source)
            WriterT(func(unWriterLoggingT)))  #540 (line in Coconut source)


    @staticmethod  #543 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #544 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #544 (line in Coconut source)


    def __repr__(self) -> str:  #546 (line in Coconut source)
        return "<WriterLoggingT>"  #546 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('writer',))  #546 (line in Coconut source)

_nullWriterLoggingT: WriterLoggingT = WriterLoggingT.__pure__(None)  #549 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #549 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def asWriterLoggingT(m: T.Any) -> WriterLoggingT:  #552 (line in Coconut source)
    """
    asWriterLoggingT :: WriterLoggingT m a -> WriterLoggingT m a
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullWriterLoggingT)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterLoggingT)  #552 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def unWriterLoggingT(m: T.Any) -> T.Any:  #559 (line in Coconut source)
    """
    unWriterLoggingT :: WriterLoggingT m a -> m (a, DList LogLine)
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(runWriterT)(asWriterLoggingT(m).writer)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unWriterLoggingT)  #559 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def runWriterLoggingT(m: T.Any) -> T.Any:  #566 (line in Coconut source)
    """
    runWriterLoggingT :: Functor m => WriterLoggingT m a -> m (a, [LogLine])
    -- the result, and the messages in order
    """  #570 (line in Coconut source)
    if TYPE_CHECKING:  #571 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #571 (line in Coconut source)
    else:  #571 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #571 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #571 (line in Coconut source)
            _coconut_match_check_4 = False  #571 (line in Coconut source)
            if TYPE_CHECKING:  #571 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #571 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_sentinel  #571 (line in Coconut source)
                x = _coconut_sentinel  #571 (line in Coconut source)
                lines = _coconut_sentinel  #571 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #571 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #571 (line in Coconut source)
            if _coconut_match_args_len == 1:  #571 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #571 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #571 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #571 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_16[1]  #571 (line in Coconut source)
                    if not _coconut_match_kwargs:  #571 (line in Coconut source)
                        _coconut_match_check_4 = True  #571 (line in Coconut source)
            if _coconut_match_check_4:  #571 (line in Coconut source)
                x = _coconut_match_set_name_x  #571 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #571 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #571 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'unWriterLoggingT(m) |> fmap$(def ((x, lines)) => (x, _lines(lines)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #571 (line in Coconut source)
            if _coconut_match_check_4 is False:  #571 (line in Coconut source)
                raise _coconut_FunctionMatchError('unWriterLoggingT(m) |> fmap$(def ((x, lines)) => (x, _lines(lines)))', _coconut_match_args, _coconut_match_kwargs)  #571 (line in Coconut source)
            return (x, _lines(lines))  #571 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), unWriterLoggingT(m))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterLoggingT)  #566 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def _lines(lines: T.Any) -> T.List[LogLine]:  #574 (line in Coconut source)
    if (isinstance)(lines, DList):  #575 (line in Coconut source)
        return _coconut_tail_call_of(toList)(lines)  #575 (line in Coconut source)
    return []  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #574 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def execWriterLoggingT(m: T.Any) -> T.Any:  #579 (line in Coconut source)
    """
    execWriterLoggingT :: Functor m => WriterLoggingT m a -> m [LogLine]
    """  #582 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runWriterLoggingT(m))  #583 (line in Coconut source)


# Logging, with where it was called from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterLoggingT)  #579 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def _caller() -> SrcLoc:  #589 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #589 (line in Coconut source)
        defaultLoc, ident, _called_from("prelude.Control.Monad.Logger"))  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caller)  #589 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def logDebug(msg: str) -> T.Any:  #594 (line in Coconut source)
    """
    logDebug :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #597 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), msg)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebug)  #594 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def logInfo(msg: str) -> T.Any:  #601 (line in Coconut source)
    """
    logInfo :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #604 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), msg)  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfo)  #601 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def logWarn(msg: str) -> T.Any:  #608 (line in Coconut source)
    """
    logWarn :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #611 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), msg)  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarn)  #608 (line in Coconut source)


@_coconut_tco  #615 (line in Coconut source)
def logError(msg: str) -> T.Any:  #615 (line in Coconut source)
    """
    logError :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), msg)  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logError)  #615 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def logOther(level: str, msg: str) -> T.Any:  #622 (line in Coconut source)
    """
    logOther :: (HasCallStack, MonadLogger m) => Text -> Text -> m ()
    -- with the name of a level of your own
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), msg)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOther)  #622 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def logDebugSH(x: T.Any) -> T.Any:  #630 (line in Coconut source)
    """
    logDebugSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), show(x))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugSH)  #630 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def logInfoSH(x: T.Any) -> T.Any:  #637 (line in Coconut source)
    """
    logInfoSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), show(x))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoSH)  #637 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def logWarnSH(x: T.Any) -> T.Any:  #644 (line in Coconut source)
    """
    logWarnSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), show(x))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnSH)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def logErrorSH(x: T.Any) -> T.Any:  #651 (line in Coconut source)
    """
    logErrorSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), show(x))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorSH)  #651 (line in Coconut source)


@_coconut_tco  #658 (line in Coconut source)
def logOtherSH(level: str, x: T.Any) -> T.Any:  #658 (line in Coconut source)
    """
    logOtherSH :: (HasCallStack, MonadLogger m, Show a) => Text -> a -> m ()
    """  #661 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), show(x))  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherSH)  #658 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def logDebugS(source: LogSource, msg: str) -> T.Any:  #665 (line in Coconut source)
    """
    logDebugS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelDebug(), msg)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugS)  #665 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def logInfoS(source: LogSource, msg: str) -> T.Any:  #672 (line in Coconut source)
    """
    logInfoS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelInfo(), msg)  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoS)  #672 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def logWarnS(source: LogSource, msg: str) -> T.Any:  #679 (line in Coconut source)
    """
    logWarnS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelWarn(), msg)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnS)  #679 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def logErrorS(source: LogSource, msg: str) -> T.Any:  #686 (line in Coconut source)
    """
    logErrorS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelError(), msg)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorS)  #686 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def logOtherS(source: LogSource, level: str, msg: str) -> T.Any:  #693 (line in Coconut source)
    """
    logOtherS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> Text -> m ()
    """  #696 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelOther(level), msg)  #697 (line in Coconut source)


# Without:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherS)  #693 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def logWithoutLoc(source: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #703 (line in Coconut source)
    """
    logWithoutLoc :: (MonadLogger m, ToLogStr msg) => LogSource -> LogLevel -> msg -> m ()
    """  #706 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(defaultLoc, source, level, msg)  #707 (line in Coconut source)


#: logOtherNS :: MonadLogger m => LogSource -> LogLevel -> Text -> m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWithoutLoc)  #703 (line in Coconut source)


logOtherNS = logWithoutLoc  #711 (line in Coconut source)
#: logOtherN :: MonadLogger m => LogLevel -> Text -> m ()
logOtherN = _coconut_partial(logWithoutLoc, "")  #713 (line in Coconut source)

#: logDebugN :: MonadLogger m => Text -> m ()
logDebugN = _coconut_partial(logOtherN, LevelDebug())  #716 (line in Coconut source)

#: logInfoN :: MonadLogger m => Text -> m ()
logInfoN = _coconut_partial(logOtherN, LevelInfo())  #719 (line in Coconut source)

#: logWarnN :: MonadLogger m => Text -> m ()
logWarnN = _coconut_partial(logOtherN, LevelWarn())  #722 (line in Coconut source)

#: logErrorN :: MonadLogger m => Text -> m ()
logErrorN = _coconut_partial(logOtherN, LevelError())  #725 (line in Coconut source)


@_coconut_tco  #728 (line in Coconut source)
def logDebugNS(source: LogSource, msg: str) -> T.Any:  #728 (line in Coconut source)
    """
    logDebugNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #731 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelDebug(), msg)  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugNS)  #728 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def logInfoNS(source: LogSource, msg: str) -> T.Any:  #735 (line in Coconut source)
    """
    logInfoNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelInfo(), msg)  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoNS)  #735 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def logWarnNS(source: LogSource, msg: str) -> T.Any:  #742 (line in Coconut source)
    """
    logWarnNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelWarn(), msg)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnNS)  #742 (line in Coconut source)


@_coconut_tco  #749 (line in Coconut source)
def logErrorNS(source: LogSource, msg: str) -> T.Any:  #749 (line in Coconut source)
    """
    logErrorNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #752 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelError(), msg)  #753 (line in Coconut source)


# With where a CallStack says:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorNS)  #749 (line in Coconut source)


def _stack_location(stack: CallStack) -> SrcLoc:  #759 (line in Coconut source)
    return next(  #759 (line in Coconut source)
        (loc for _, loc in stack.calls), defaultLoc)  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack_location)  #759 (line in Coconut source)


@_coconut_tco  #764 (line in Coconut source)
def logOtherCS(stack: CallStack, level: LogLevel, msg: str) -> T.Any:  #764 (line in Coconut source)
    """
    logOtherCS :: MonadLogger m => CallStack -> LogLevel -> Text -> m ()
    """  #767 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_stack_location(stack), "", level, msg)  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherCS)  #764 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def logDebugCS(stack: CallStack, msg: str) -> T.Any:  #771 (line in Coconut source)
    """
    logDebugCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #774 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelDebug(), msg)  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugCS)  #771 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def logInfoCS(stack: CallStack, msg: str) -> T.Any:  #778 (line in Coconut source)
    """
    logInfoCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #781 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelInfo(), msg)  #782 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoCS)  #778 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def logWarnCS(stack: CallStack, msg: str) -> T.Any:  #785 (line in Coconut source)
    """
    logWarnCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelWarn(), msg)  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnCS)  #785 (line in Coconut source)


@_coconut_tco  #792 (line in Coconut source)
def logErrorCS(stack: CallStack, msg: str) -> T.Any:  #792 (line in Coconut source)
    """
    logErrorCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelError(), msg)  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorCS)  #792 (line in Coconut source)


__all__ = [  #799 (line in Coconut source)
    "LevelDebug",  #800 (line in Coconut source)
    "LevelInfo",  #801 (line in Coconut source)
    "LevelWarn",  #802 (line in Coconut source)
    "LevelError",  #803 (line in Coconut source)
    "LevelOther",  #804 (line in Coconut source)
    "LogSource",  #805 (line in Coconut source)
    "LogStr",  #806 (line in Coconut source)
    "LogLine",  #807 (line in Coconut source)
    "LogFunc",  #808 (line in Coconut source)
    "logInfo",  #809 (line in Coconut source)
    "LogLevel",  #810 (line in Coconut source)
    "Loc",  #811 (line in Coconut source)
    "defaultLoc",  #812 (line in Coconut source)
    "toLogStr",  #813 (line in Coconut source)
    "fromLogStr",  #814 (line in Coconut source)
    "defaultLogStr",  #815 (line in Coconut source)
    "defaultOutput",  #816 (line in Coconut source)
    "MonadLogger",  #817 (line in Coconut source)
    "MonadLoggerIO",  #818 (line in Coconut source)
    "monadLoggerLog",  #819 (line in Coconut source)
    "askLoggerIO",  #820 (line in Coconut source)
    "LoggingT",  #821 (line in Coconut source)
    "asLoggingT",  #822 (line in Coconut source)
    "loggingT",  #823 (line in Coconut source)
    "runLoggingT",  #824 (line in Coconut source)
    "mapLoggingT",  #825 (line in Coconut source)
    "filterLogger",  #826 (line in Coconut source)
    "runStderrLoggingT",  #827 (line in Coconut source)
    "runStdoutLoggingT",  #828 (line in Coconut source)
    "runFileLoggingT",  #829 (line in Coconut source)
    "runChanLoggingT",  #830 (line in Coconut source)
    "unChanLoggingT",  #831 (line in Coconut source)
    "withChannelLogger",  #832 (line in Coconut source)
    "NoLoggingT",  #833 (line in Coconut source)
    "asNoLoggingT",  #834 (line in Coconut source)
    "noLoggingT",  #835 (line in Coconut source)
    "runNoLoggingT",  #836 (line in Coconut source)
    "mapNoLoggingT",  #837 (line in Coconut source)
    "WriterLoggingT",  #838 (line in Coconut source)
    "asWriterLoggingT",  #839 (line in Coconut source)
    "unWriterLoggingT",  #840 (line in Coconut source)
    "runWriterLoggingT",  #841 (line in Coconut source)
    "execWriterLoggingT",  #842 (line in Coconut source)
    "logDebug",  #843 (line in Coconut source)
    "logWarn",  #844 (line in Coconut source)
    "logError",  #845 (line in Coconut source)
    "logOther",  #846 (line in Coconut source)
    "logDebugSH",  #847 (line in Coconut source)
    "logInfoSH",  #848 (line in Coconut source)
    "logWarnSH",  #849 (line in Coconut source)
    "logErrorSH",  #850 (line in Coconut source)
    "logOtherSH",  #851 (line in Coconut source)
    "logDebugS",  #852 (line in Coconut source)
    "logInfoS",  #853 (line in Coconut source)
    "logWarnS",  #854 (line in Coconut source)
    "logErrorS",  #855 (line in Coconut source)
    "logOtherS",  #856 (line in Coconut source)
    "logWithoutLoc",  #857 (line in Coconut source)
    "logOtherNS",  #858 (line in Coconut source)
    "logOtherN",  #859 (line in Coconut source)
    "logDebugN",  #860 (line in Coconut source)
    "logInfoN",  #861 (line in Coconut source)
    "logWarnN",  #862 (line in Coconut source)
    "logErrorN",  #863 (line in Coconut source)
    "logDebugNS",  #864 (line in Coconut source)
    "logInfoNS",  #865 (line in Coconut source)
    "logWarnNS",  #866 (line in Coconut source)
    "logErrorNS",  #867 (line in Coconut source)
    "logOtherCS",  #868 (line in Coconut source)
    "logDebugCS",  #869 (line in Coconut source)
    "logInfoCS",  #870 (line in Coconut source)
    "logWarnCS",  #871 (line in Coconut source)
    "logErrorCS"]  #872 (line in Coconut source)
