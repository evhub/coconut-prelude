#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb09ced4e

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.show import show  #32 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Unit  #33 (line in Coconut source)
from prelude.base.types import maybe  #33 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #34 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #34 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #34 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import TBChan  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import isFullTBChan  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import newTBChanIO  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import tryReadTBChan  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import writeTBChan  #35 (line in Coconut source)
from prelude.Control.Exception import bracket  #38 (line in Coconut source)
from prelude.Control.Monad import forever  #39 (line in Coconut source)
from prelude.Control.Monad import when  #39 (line in Coconut source)
from prelude.Control.Monad.Catch import onException  #40 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #41 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #44 (line in Coconut source)
from prelude.Data.DList import DList  #45 (line in Coconut source)
from prelude.Data.DList import singleton  #45 (line in Coconut source)
from prelude.Data.DList import toList  #45 (line in Coconut source)
from prelude.GHC.Stack import CallStack  #46 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #46 (line in Coconut source)
from prelude.GHC.Stack import _called_from  #46 (line in Coconut source)
from prelude.System.IO import AppendMode  #47 (line in Coconut source)
from prelude.System.IO import Handle  #47 (line in Coconut source)
from prelude.System.IO import LineBuffering  #47 (line in Coconut source)
from prelude.System.IO import hClose  #47 (line in Coconut source)
from prelude.System.IO import hPutStr  #47 (line in Coconut source)
from prelude.System.IO import hSetBuffering  #47 (line in Coconut source)
from prelude.System.IO import openFile  #47 (line in Coconut source)
from prelude.System.IO import stderr  #47 (line in Coconut source)
from prelude.System.IO import stdout  #47 (line in Coconut source)
from prelude.util import deriving  #50 (line in Coconut source)


# Messages:


class _coconut_union_LogLevel(_coconut.union_base):  #56 (line in Coconut source)
    """
    data LogLevel = LevelDebug | LevelInfo | LevelWarn | LevelError | LevelOther Text
    """  #59 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LevelDebug], _coconut.typing.Type[LevelInfo], _coconut.typing.Type[LevelWarn], _coconut.typing.Type[LevelError], _coconut.typing.Type[LevelOther]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LogLevel]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('LevelDebug', 'LevelInfo', 'LevelWarn', 'LevelError', 'LevelOther')  #56 (line in Coconut source)
_coconut.class_named(_coconut_py_str('LogLevel'))(_coconut_union_LogLevel)  #56 (line in Coconut source)
class LevelDebug(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelDebug", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

class LevelInfo(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelInfo", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

class LevelWarn(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelWarn", ()), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ()  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

class LevelError(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelError", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class LevelOther(_coconut_union_LogLevel, _coconut.typing.NamedTuple("LevelOther", [("name", 'str')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('name',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        name: str  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #64 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    LogLevel = LevelDebug | LevelInfo | LevelWarn | LevelError | LevelOther  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_LogLevel.__union_variants__ = (LevelDebug, LevelInfo, LevelWarn, LevelError, LevelOther)  #56 (line in Coconut source)
    _coconut_union_LogLevel.__union__ = _coconut_union_LogLevel  #56 (line in Coconut source)
    LogLevel = _coconut_union_LogLevel  #56 (line in Coconut source)

deriving("Ord", "Read")(LogLevel)  #67 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    LogSource = _coconut.TypeAliasType("LogSource", 'str')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    LogSource = _coconut_type_alias('LogSource', 'str', _coconut.globals())  #69 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    LogStr = _coconut.TypeAliasType("LogStr", 'str')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    LogStr = _coconut_type_alias('LogStr', 'str', _coconut.globals())  #70 (line in Coconut source)


#: -- where a message was logged (Haskell's Loc also has a package and columns)
Loc = SrcLoc  #73 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    LogLine = _coconut.TypeAliasType("LogLine", '(_coconut.typing.Tuple[SrcLoc, LogSource, LogLevel, LogStr])')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    LogLine = _coconut_type_alias('LogLine', '(_coconut.typing.Tuple[SrcLoc, LogSource, LogLevel, LogStr])', _coconut.globals())  #74 (line in Coconut source)

if TYPE_CHECKING:  #75 (line in Coconut source)
    LogFunc = _coconut.TypeAliasType("LogFunc", '_coconut.typing.Callable[[SrcLoc, LogSource, LogLevel, LogStr], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    LogFunc = _coconut_type_alias('LogFunc', '_coconut.typing.Callable[[SrcLoc, LogSource, LogLevel, LogStr], IO[Unit]]', _coconut.globals())  #75 (line in Coconut source)


#: defaultLoc :: Loc
#: -- the location of a message that doesn't say where it's from
defaultLoc = SrcLoc("<unknown>", "<unknown>", 0)  #79 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def toLogStr(msg: T.Any) -> str:  #82 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- overridden by the __toLogStr__ method
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_match_params('0 msg', {"msg": 'T.Any', "return": 'str'})  #86 (line in Coconut source)
    def toLogStr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- overridden by the __toLogStr__ method
    """  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #82 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #88 (line in Coconut source)
                msg = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #88 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_0  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #88 (line in Coconut source)
                if (defines)(msg, "__toLogStr__"):  #88 (line in Coconut source)

                    return _coconut_tail_call_of(method(msg, "__toLogStr__"))()  #88 (line in Coconut source)
                else:  #88 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #89 (line in Coconut source)
                msg = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #89 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #89 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_1  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #89 (line in Coconut source)

                return str(msg)  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #90 (line in Coconut source)
                msg = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #90 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (bytes, bytearray)):  #90 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_2  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #90 (line in Coconut source)

                return _coconut_tail_call_of(msg.decode)(errors="replace")  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #91 (line in Coconut source)
                msg = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #91 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, float)):  #91 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_3  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #91 (line in Coconut source)

                return _coconut_tail_call_of(show)(msg)  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #92 (line in Coconut source)
                msg = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #92 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_4  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #92 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToLogStr", msg)  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLogStr:', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




@_coconut_tco  #95 (line in Coconut source)
def fromLogStr(msg: LogStr) -> bytes:  #95 (line in Coconut source)
    """
    fromLogStr :: LogStr -> ByteString
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(msg.encode)()  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLogStr)  #95 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    def _level_name(level: LogLevel) -> str:  #102 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    @_coconut_match_params('0 level', {"level": 'LogLevel', "return": 'str'})  #102 (line in Coconut source)
    def _level_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #102 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        if not _coconut_match_check_1:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #104 (line in Coconut source)
                name = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, LevelOther):  #104 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is LevelOther and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, LevelOther, 'LevelOther', 1)  #104 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                name = _coconut_match_set_name_name  #104 (line in Coconut source)

                return name  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_sentinel  #105 (line in Coconut source)
                level = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #105 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_7  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                level = _coconut_match_set_name_level  #105 (line in Coconut source)

                return type(level).__name__[len("Level"):]  #105 (line in Coconut source)



        if _coconut_match_check_1 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level_name:', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)




def defaultLogStr(loc: SrcLoc, source: LogSource, level: LogLevel, msg: LogStr) -> LogStr:  #108 (line in Coconut source)
    """
    defaultLogStr :: Loc -> LogSource -> LogLevel -> LogStr -> LogStr
    -- "[Info#source] message @(module file:line)" and a newline
    """  #112 (line in Coconut source)
    _coconut_where_origin_0 = "#" + source if source else ""  #114 (line in Coconut source)
    _coconut_where_place_0 = "" if loc == defaultLoc else f" @({loc.srcLocModule} {loc.srcLocFile}:{loc.srcLocStartLine})"  #115 (line in Coconut source)


    return f"[{_level_name(level)}{_coconut_where_origin_0}] {msg}{_coconut_where_place_0}\n"  #113 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLogStr)  #108 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def defaultOutput(h: Handle, loc: SrcLoc, source: LogSource, level: LogLevel, msg: LogStr) -> IO[Unit]:  #118 (line in Coconut source)
    """
    defaultOutput :: Handle -> Loc -> LogSource -> LogLevel -> LogStr -> IO ()
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, defaultLogStr(loc, source, level, msg))  #122 (line in Coconut source)


# The classes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOutput)  #118 (line in Coconut source)


class MonadLogger(T.Protocol):  #128 (line in Coconut source)
    """
    class Monad m => MonadLogger m where
        monadLoggerLog :: ToLogStr msg => Loc -> LogSource -> LogLevel -> msg -> m ()
    -- a transformer without the method logs in its inner monad
    """  #133 (line in Coconut source)
    @staticmethod  #134 (line in Coconut source)
    def __monadLoggerLog__(loc: SrcLoc, source: LogSource, level: LogLevel, msg: LogStr, /) -> T.Any:  #135 (line in Coconut source)
        ...  #135 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #135 (line in Coconut source)

class MonadLoggerIO(MonadLogger, T.Protocol):  #138 (line in Coconut source)
    """
    class (MonadLogger m, MonadIO m) => MonadLoggerIO m where
        askLoggerIO :: m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
    """  #142 (line in Coconut source)
    @staticmethod  #143 (line in Coconut source)
    def __askLoggerIO__() -> T.Any:  #144 (line in Coconut source)
        ...  #144 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #144 (line in Coconut source)

if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _log_at(line: LogLine, example: T.Any) -> T.Any:  #147 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('0 line, example', {"line": 'LogLine', "example": 'T.Any', "return": 'T.Any'})  #148 (line in Coconut source)
    def _log_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #147 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #149 (line in Coconut source)
                line = _coconut_sentinel  #149 (line in Coconut source)
                example = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #149 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #149 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_8  #149 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_9  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                line = _coconut_match_set_name_line  #149 (line in Coconut source)
                example = _coconut_match_set_name_example  #149 (line in Coconut source)
                if (defines)(example, "__monadLoggerLog__"):  #149 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__monadLoggerLog__"))(*line)  #149 (line in Coconut source)
                else:  #149 (line in Coconut source)
                    _coconut_match_check_2 = False  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #150 (line in Coconut source)
                line = _coconut_sentinel  #150 (line in Coconut source)
                example = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #150 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #150 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_10  #150 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_11  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                line = _coconut_match_set_name_line  #150 (line in Coconut source)
                example = _coconut_match_set_name_example  #150 (line in Coconut source)
                if (defines)(example, "__lift__"):  #150 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(monadLoggerLog(*line))  #150 (line in Coconut source)
                else:  #150 (line in Coconut source)
                    _coconut_match_check_2 = False  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #151 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #151 (line in Coconut source)
                example = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #151 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_12  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                example = _coconut_match_set_name_example  #151 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLogger", example)  #151 (line in Coconut source)



        if _coconut_match_check_2 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_at:', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




@_coconut_tco  #154 (line in Coconut source)
def monadLoggerLog(loc: SrcLoc, source: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #154 (line in Coconut source)
    """
    monadLoggerLog :: (MonadLogger m, ToLogStr msg) => Loc -> LogSource -> LogLevel -> msg -> m ()
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("monadLoggerLog", _coconut_partial(_log_at, (loc, source, level, toLogStr(msg))))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadLoggerLog)  #154 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _ask_logger_at(example: T.Any) -> T.Any:  #161 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #162 (line in Coconut source)
    def _ask_logger_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #161 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #161 (line in Coconut source)
        if not _coconut_match_check_3:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #163 (line in Coconut source)
                example = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #163 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_3 = True  #163 (line in Coconut source)
            if _coconut_match_check_3:  #163 (line in Coconut source)
                example = _coconut_match_set_name_example  #163 (line in Coconut source)
                if (defines)(example, "__askLoggerIO__"):  #163 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__askLoggerIO__"))()  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_3 = False  #163 (line in Coconut source)

        if not _coconut_match_check_3:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #164 (line in Coconut source)
                example = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #164 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_14  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_3 = True  #164 (line in Coconut source)
            if _coconut_match_check_3:  #164 (line in Coconut source)
                example = _coconut_match_set_name_example  #164 (line in Coconut source)
                if (defines)(example, "__lift__"):  #164 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(askLoggerIO)  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut_match_check_3 = False  #164 (line in Coconut source)

        if not _coconut_match_check_3:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #165 (line in Coconut source)
                example = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #165 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_15  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_3 = True  #165 (line in Coconut source)
            if _coconut_match_check_3:  #165 (line in Coconut source)
                example = _coconut_match_set_name_example  #165 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLoggerIO", example)  #165 (line in Coconut source)


#: askLoggerIO :: MonadLoggerIO m => m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
#: -- how messages are logged here, for logging from IO (or another thread)

        if _coconut_match_check_3 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ask_logger_at:', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




askLoggerIO: T.Any = ByType("askLoggerIO", _ask_logger_at)  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


# LoggingT:


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #184 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #198 (line in Coconut source)
if TYPE_CHECKING:  #176 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.typing.Tuple['ReaderT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #176 (line in Coconut source)
        __match_args__ = ('reader',)  #176 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT') -> 'LoggingT[_coconut.typing.Any, _coconut.typing.Any]':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def reader(self) -> 'ReaderT':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.typing.NamedTuple("LoggingT", [("reader", 'ReaderT')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #176 (line in Coconut source)
        __slots__ = ()  #176 (line in Coconut source)
class LoggingT(_coconut_data_fields_LoggingT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #176 (line in Coconut source)
    """
    newtype LoggingT m a = LoggingT { runLoggingT :: (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a }
    -- a Monad, MonadTrans, MonadIO, MonadUnliftIO, and Alternative; get, ask,
    --  catch, etc. work in it if they do in m (loggingT makes one from a
    --  function)
    """  #182 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('reader',)  #176 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #176 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #176 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        reader: ReaderT  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)

    @staticmethod  #183 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> LoggingT[T.Any, _coconut_typevar_B_0]:  #184 (line in Coconut source)
        return LoggingT(ReaderT.__pure__(x))  #184 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #186 (line in Coconut source)
        return LoggingT(self.reader.__fmap__(func))  #186 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #188 (line in Coconut source)
        return LoggingT(  #188 (line in Coconut source)
            self.reader.__bind__(lambda x: asLoggingT(func(x)).reader))  #189 (line in Coconut source)


    @staticmethod  #192 (line in Coconut source)
    def __fail__(msg: str) -> LoggingT:  #193 (line in Coconut source)
        return LoggingT(ReaderT.__fail__(msg))  #193 (line in Coconut source)


    @staticmethod  #195 (line in Coconut source)
    def __empty__() -> LoggingT:  #196 (line in Coconut source)
        return LoggingT(ReaderT.__empty__())  #196 (line in Coconut source)


    def __alt__(self, other: LoggingT[_coconut_typevar_M_0, _coconut_typevar_B_3]) -> LoggingT[_coconut_typevar_M_0, _coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #198 (line in Coconut source)
        return LoggingT(self.reader.__alt__(other.reader))  #198 (line in Coconut source)


    @staticmethod  #200 (line in Coconut source)
    def __lift__(m: T.Any) -> LoggingT:  #201 (line in Coconut source)
        return LoggingT(ReaderT.__lift__(m))  #201 (line in Coconut source)


    @staticmethod  #203 (line in Coconut source)
    def __liftIO__(io: T.Any) -> LoggingT:  #204 (line in Coconut source)
        return LoggingT(ReaderT.__liftIO__(io))  #204 (line in Coconut source)


    @staticmethod  #206 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def __monadLoggerLog__(loc: SrcLoc, source: LogSource, level: LogLevel, msg: LogStr) -> LoggingT:  #207 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(lambda logger: liftIO(logger(loc, source, level, msg)))  #208 (line in Coconut source)


    @staticmethod  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def __askLoggerIO__() -> LoggingT:  #211 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(pure)  #211 (line in Coconut source)


    @staticmethod  #213 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def __controlT__(func: T.Any) -> LoggingT:  #214 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(lambda logger: func(_coconut_complex_partial(runLoggingT, {1: logger}, 2, ())))  #214 (line in Coconut source)


    @staticmethod  #216 (line in Coconut source)
    @_coconut_tco  #217 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #217 (line in Coconut source)


    @staticmethod  #219 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def __withRunInIO__(inner: T.Any) -> LoggingT:  #220 (line in Coconut source)
        return _coconut_tail_call_of(LoggingT.__controlT__)(lambda run: withRunInIO(lambda run_io: inner(_coconut_base_compose(run, (run_io, 0, False)))))  #221 (line in Coconut source)


    @_coconut_tco  #223 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> LoggingT:  #223 (line in Coconut source)
        return _coconut_tail_call_of(mapLoggingT)(nat, self)  #223 (line in Coconut source)


    def __repr__(self) -> str:  #225 (line in Coconut source)
        return "<LoggingT>"  #225 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #225 (line in Coconut source)

_nullLoggingT: LoggingT = LoggingT.__pure__(None)  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def asLoggingT(m: T.Any) -> LoggingT:  #231 (line in Coconut source)
    """
    asLoggingT :: LoggingT m a -> LoggingT m a
    -- resolves placeholders like pure(x), lift(m), and logInfo(msg) to LoggingT
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullLoggingT)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLoggingT)  #231 (line in Coconut source)


def loggingT(func: _coconut.typing.Callable[[LogFunc], T.Any]) -> LoggingT:  #239 (line in Coconut source)
    """
    LoggingT :: ((Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a) -> LoggingT m a
    """  #242 (line in Coconut source)
    return LoggingT(ReaderT(func))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loggingT)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def runLoggingT(m: T.Any, logger: LogFunc) -> T.Any:  #246 (line in Coconut source)
    """
    runLoggingT :: LoggingT m a -> (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a
    -- logger logs each message
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asLoggingT(m).reader, logger)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLoggingT)  #246 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def mapLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> LoggingT:  #254 (line in Coconut source)
    """
    mapLoggingT :: (m a -> n b) -> LoggingT m a -> LoggingT n b
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: func(runLoggingT(m, logger)))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapLoggingT)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def filterLogger(pred: _coconut.typing.Callable[[LogSource, LogLevel], bool], m: T.Any) -> LoggingT:  #261 (line in Coconut source)
    """
    filterLogger :: (LogSource -> LogLevel -> Bool) -> LoggingT m a -> LoggingT m a
    -- only logs the messages whose source and level satisfy pred
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: runLoggingT(  #266 (line in Coconut source)
        m, lambda loc, source, level, msg: when(pred(source, level), logger(loc, source, level, msg))))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterLogger)  #261 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def runStderrLoggingT(m: T.Any) -> T.Any:  #271 (line in Coconut source)
    """
    runStderrLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stderr))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStderrLoggingT)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def runStdoutLoggingT(m: T.Any) -> T.Any:  #278 (line in Coconut source)
    """
    runStdoutLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stdout))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStdoutLoggingT)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def runFileLoggingT(path: str, m: T.Any) -> T.Any:  #285 (line in Coconut source)
    """
    runFileLoggingT :: MonadBaseControl IO m => FilePath -> LoggingT m a -> m a
    -- appends to a file
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: bracket(  #290 (line in Coconut source)
        openFile(path, AppendMode()),  #291 (line in Coconut source)
        hClose,  #292 (line in Coconut source)
        lambda h: (seqM)(hSetBuffering(h, LineBuffering()), run(runLoggingT(m, _coconut_partial(defaultOutput, h))))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFileLoggingT)  #285 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def runChanLoggingT(chan: Chan[LogLine], m: T.Any) -> T.Any:  #297 (line in Coconut source)
    """
    runChanLoggingT :: MonadIO m => Chan LogLine -> LoggingT m a -> m a
    -- writes the messages to a channel, for unChanLoggingT to log in another
    --  thread
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, lambda *line: writeChan(chan, line))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runChanLoggingT)  #297 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def unChanLoggingT(chan: Chan[LogLine]) -> T.Any:  #306 (line in Coconut source)
    """
    unChanLoggingT :: (MonadLogger m, MonadIO m) => Chan LogLine -> m void
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(forever)((bind)(liftIO(readChan(chan)), (lambda line: monadLoggerLog(*line))))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unChanLoggingT)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def withChannelLogger(size: int, m: T.Any) -> LoggingT:  #313 (line in Coconut source)
    """
    withChannelLogger :: (MonadBaseControl IO m, MonadIO m) => Int -> LoggingT m a -> LoggingT m a
    -- keeps the last size messages, and only logs them if m throws an
    --  exception
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: (bind)(liftIO(newTBChanIO(size)),  #319 (line in Coconut source)
        (lambda chan: (onException)(runLoggingT(m, lambda *line: _keep_last(chan, logger(*line))), liftIO(_dump(chan))))))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withChannelLogger)  #313 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _keep_last(chan: TBChan[T.Any], action: IO[T.Any]) -> IO[Unit]:  #324 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #325 (line in Coconut source)
        (seqM)(((bind)(isFullTBChan(chan), (lambda is_full: when(is_full, tryReadTBChan(chan))))), writeTBChan(chan, action)))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_last)  #324 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def _dump(chan: TBChan[IO[T.Any]]) -> IO[Unit]:  #330 (line in Coconut source)
    """Runs the actions that are in chan."""  #331 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(tryReadTBChan(chan)), _coconut_lambda_partial(maybe, IO.__pure__(()), lambda action: (seqM)(action, _dump(chan))))  #332 (line in Coconut source)


# NoLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dump)  #330 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #338 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #338 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #344 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #348 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #358 (line in Coconut source)
if TYPE_CHECKING:  #338 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.Tuple['LoggingT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #338 (line in Coconut source)
        __match_args__ = ('logging',)  #338 (line in Coconut source)
        def __new__(cls, logging: 'LoggingT') -> 'NoLoggingT[_coconut.typing.Any, _coconut.typing.Any]':  #338 (line in Coconut source)
            raise _coconut.NotImplementedError()  #338 (line in Coconut source)
        @_coconut.property  #338 (line in Coconut source)
        def logging(self) -> 'LoggingT':  #338 (line in Coconut source)
            raise _coconut.NotImplementedError()  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.NamedTuple("NoLoggingT", [("logging", 'LoggingT')]), _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #338 (line in Coconut source)
        __slots__ = ()  #338 (line in Coconut source)
class NoLoggingT(_coconut_data_fields_NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #338 (line in Coconut source)
    """
    newtype NoLoggingT m a = NoLoggingT { runNoLoggingT :: m a }
    -- throws messages away
    """  #342 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ('logging',)  #338 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #338 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #338 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        logging: LoggingT  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logging,) = _coconut.data_field_getters(1)  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)

    @staticmethod  #343 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_4) -> NoLoggingT[T.Any, _coconut_typevar_B_4]:  #344 (line in Coconut source)
        return NoLoggingT(LoggingT.__pure__(x))  #344 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_5]) -> NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_5]:  #346 (line in Coconut source)
        return NoLoggingT(self.logging.__fmap__(func))  #346 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_6]]) -> NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_6]:  #348 (line in Coconut source)
        return NoLoggingT(  #348 (line in Coconut source)
            self.logging.__bind__(lambda x: asNoLoggingT(func(x)).logging))  #349 (line in Coconut source)


    @staticmethod  #352 (line in Coconut source)
    def __fail__(msg: str) -> NoLoggingT:  #353 (line in Coconut source)
        return NoLoggingT(LoggingT.__fail__(msg))  #353 (line in Coconut source)


    @staticmethod  #355 (line in Coconut source)
    def __empty__() -> NoLoggingT:  #356 (line in Coconut source)
        return NoLoggingT(LoggingT.__empty__())  #356 (line in Coconut source)


    def __alt__(self, other: NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_B_7]) -> NoLoggingT[_coconut_typevar_M_1, _coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_7]]:  #358 (line in Coconut source)
        return NoLoggingT(  #358 (line in Coconut source)
            self.logging.__alt__(other.logging))  #359 (line in Coconut source)


    @staticmethod  #362 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    def __lift__(m: T.Any) -> NoLoggingT:  #363 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(m)  #363 (line in Coconut source)


    @staticmethod  #365 (line in Coconut source)
    @_coconut_tco  #366 (line in Coconut source)
    def __liftIO__(io: T.Any) -> NoLoggingT:  #366 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(liftIO(io))  #366 (line in Coconut source)


    @staticmethod  #368 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    def __monadLoggerLog__(loc: SrcLoc, source: LogSource, level: LogLevel, msg: LogStr) -> NoLoggingT:  #369 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(()))  #370 (line in Coconut source)


    @staticmethod  #372 (line in Coconut source)
    @_coconut_tco  #373 (line in Coconut source)
    def __askLoggerIO__() -> NoLoggingT:  #373 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(_no_logger))  #373 (line in Coconut source)


    @staticmethod  #375 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    def __controlT__(func: T.Any) -> NoLoggingT:  #376 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(func(runNoLoggingT))  #376 (line in Coconut source)


    @staticmethod  #378 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #379 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #379 (line in Coconut source)


    @staticmethod  #381 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def __withRunInIO__(inner: T.Any) -> NoLoggingT:  #382 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(withRunInIO(lambda run_io: inner(_coconut_base_compose(runNoLoggingT, (run_io, 0, False)))))  #383 (line in Coconut source)


    @_coconut_tco  #385 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> NoLoggingT:  #385 (line in Coconut source)
        return _coconut_tail_call_of(mapNoLoggingT)(nat, self)  #385 (line in Coconut source)


    def __repr__(self) -> str:  #387 (line in Coconut source)
        return "<NoLoggingT>"  #387 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logging',))  #387 (line in Coconut source)

_nullNoLoggingT: NoLoggingT = NoLoggingT.__pure__(None)  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _no_logger(loc: SrcLoc, source: LogSource, level: LogLevel, msg: LogStr) -> IO[Unit]:  #393 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_logger)  #393 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def asNoLoggingT(m: T.Any) -> NoLoggingT:  #396 (line in Coconut source)
    """
    asNoLoggingT :: NoLoggingT m a -> NoLoggingT m a
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullNoLoggingT)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asNoLoggingT)  #396 (line in Coconut source)


def noLoggingT(m: T.Any) -> NoLoggingT:  #403 (line in Coconut source)
    """
    NoLoggingT :: m a -> NoLoggingT m a
    """  #406 (line in Coconut source)
    return NoLoggingT(LoggingT.__lift__(m))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLoggingT)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def runNoLoggingT(m: T.Any) -> T.Any:  #410 (line in Coconut source)
    """
    runNoLoggingT :: NoLoggingT m a -> m a
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(asNoLoggingT(m).logging, _no_logger)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNoLoggingT)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def mapNoLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> NoLoggingT:  #417 (line in Coconut source)
    """
    mapNoLoggingT :: (m a -> n b) -> NoLoggingT m a -> NoLoggingT n b
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(noLoggingT)(func(runNoLoggingT(m)))  #421 (line in Coconut source)


# WriterLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapNoLoggingT)  #417 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #427 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #427 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #433 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #435 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #437 (line in Coconut source)
if TYPE_CHECKING:  #427 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.typing.Tuple['WriterT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #427 (line in Coconut source)
        __match_args__ = ('writer',)  #427 (line in Coconut source)
        def __new__(cls, writer: 'WriterT') -> 'WriterLoggingT[_coconut.typing.Any, _coconut.typing.Any]':  #427 (line in Coconut source)
            raise _coconut.NotImplementedError()  #427 (line in Coconut source)
        @_coconut.property  #427 (line in Coconut source)
        def writer(self) -> 'WriterT':  #427 (line in Coconut source)
            raise _coconut.NotImplementedError()  #427 (line in Coconut source)
else:  #427 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.typing.NamedTuple("WriterLoggingT", [("writer", 'WriterT')]), _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #427 (line in Coconut source)
        __slots__ = ()  #427 (line in Coconut source)
class WriterLoggingT(_coconut_data_fields_WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_A_2], Monadic[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #427 (line in Coconut source)
    """
    newtype WriterLoggingT m a = WriterLoggingT { unWriterLoggingT :: m (a, DList LogLine) }
    -- collects messages, for a program with no IO, or a test
    """  #431 (line in Coconut source)
    __slots__ = ()  #427 (line in Coconut source)
    _coconut_is_data = True  #427 (line in Coconut source)
    __match_args__ = ('writer',)  #427 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #427 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #427 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #427 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #427 (line in Coconut source)
    def __eq__(self, other):  #427 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #427 (line in Coconut source)
    def __hash__(self):  #427 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #427 (line in Coconut source)
    if not TYPE_CHECKING:  #427 (line in Coconut source)
        writer: WriterT  #427 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #427 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #427 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #427 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #427 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (writer,) = _coconut.data_field_getters(1)  #427 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #427 (line in Coconut source)

    @staticmethod  #432 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_8) -> WriterLoggingT[T.Any, _coconut_typevar_B_8]:  #433 (line in Coconut source)
        return WriterLoggingT(WriterT.__pure__(x))  #433 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_9]) -> WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_B_9]:  #435 (line in Coconut source)
        return WriterLoggingT(self.writer.__fmap__(func))  #435 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_B_10]]) -> WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_B_10]:  #437 (line in Coconut source)
        return WriterLoggingT(  #437 (line in Coconut source)
            self.writer.__bind__(lambda x: asWriterLoggingT(func(x)).writer))  #438 (line in Coconut source)


    @staticmethod  #441 (line in Coconut source)
    def __fail__(msg: str) -> WriterLoggingT:  #442 (line in Coconut source)
        return WriterLoggingT(WriterT.__fail__(msg))  #442 (line in Coconut source)


    @staticmethod  #444 (line in Coconut source)
    def __lift__(m: T.Any) -> WriterLoggingT:  #445 (line in Coconut source)
        return WriterLoggingT(WriterT.__lift__(m))  #445 (line in Coconut source)


    @staticmethod  #447 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WriterLoggingT:  #448 (line in Coconut source)
        return WriterLoggingT(WriterT.__liftIO__(io))  #448 (line in Coconut source)


    @staticmethod  #450 (line in Coconut source)
    def __monadLoggerLog__(loc: SrcLoc, source: LogSource, level: LogLevel, msg: LogStr) -> WriterLoggingT:  #451 (line in Coconut source)
        return WriterLoggingT(WriterT.__writer__(((), singleton((loc, source, level, msg)))))  #452 (line in Coconut source)


    @staticmethod  #454 (line in Coconut source)
    def __controlT__(func: T.Any) -> WriterLoggingT:  #455 (line in Coconut source)
        return WriterLoggingT(WriterT(func(unWriterLoggingT)))  #455 (line in Coconut source)


    @staticmethod  #457 (line in Coconut source)
    @_coconut_tco  #458 (line in Coconut source)
    def __resultT__(state: (_coconut.typing.Tuple[T.Any, T.Any])) -> Maybe[T.Any]:  #458 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state[0])  #458 (line in Coconut source)


    def __repr__(self) -> str:  #460 (line in Coconut source)
        return "<WriterLoggingT>"  #460 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('writer',))  #460 (line in Coconut source)

_nullWriterLoggingT: WriterLoggingT = WriterLoggingT.__pure__(None)  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #463 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def asWriterLoggingT(m: T.Any) -> WriterLoggingT:  #466 (line in Coconut source)
    """
    asWriterLoggingT :: WriterLoggingT m a -> WriterLoggingT m a
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullWriterLoggingT)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterLoggingT)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def unWriterLoggingT(m: T.Any) -> T.Any:  #473 (line in Coconut source)
    """
    unWriterLoggingT :: WriterLoggingT m a -> m (a, DList LogLine)
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(runWriterT)(asWriterLoggingT(m).writer)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unWriterLoggingT)  #473 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def runWriterLoggingT(m: T.Any) -> T.Any:  #480 (line in Coconut source)
    """
    runWriterLoggingT :: Functor m => WriterLoggingT m a -> m (a, [LogLine])
    -- the result, and the messages in order
    """  #484 (line in Coconut source)
    if TYPE_CHECKING:  #485 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #485 (line in Coconut source)
    else:  #485 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #485 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #485 (line in Coconut source)
            _coconut_match_check_4 = False  #485 (line in Coconut source)
            if TYPE_CHECKING:  #485 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #485 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_sentinel  #485 (line in Coconut source)
                x = _coconut_sentinel  #485 (line in Coconut source)
                lines = _coconut_sentinel  #485 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #485 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #485 (line in Coconut source)
            if _coconut_match_args_len == 1:  #485 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #485 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #485 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #485 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_16[1]  #485 (line in Coconut source)
                    if not _coconut_match_kwargs:  #485 (line in Coconut source)
                        _coconut_match_check_4 = True  #485 (line in Coconut source)
            if _coconut_match_check_4:  #485 (line in Coconut source)
                x = _coconut_match_set_name_x  #485 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #485 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #485 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'unWriterLoggingT(m) |> fmap$(def ((x, lines)) => (x, _lines(lines)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #485 (line in Coconut source)
            if _coconut_match_check_4 is False:  #485 (line in Coconut source)
                raise _coconut_FunctionMatchError('unWriterLoggingT(m) |> fmap$(def ((x, lines)) => (x, _lines(lines)))', _coconut_match_args, _coconut_match_kwargs)  #485 (line in Coconut source)
            return (x, _lines(lines))  #485 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), unWriterLoggingT(m))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterLoggingT)  #480 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _lines(lines: T.Any) -> T.List[LogLine]:  #488 (line in Coconut source)
    if (isinstance)(lines, DList):  #488 (line in Coconut source)
        return _coconut_tail_call_of(toList)(lines)  #488 (line in Coconut source)
    return []  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #488 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def execWriterLoggingT(m: T.Any) -> T.Any:  #491 (line in Coconut source)
    """
    execWriterLoggingT :: Functor m => WriterLoggingT m a -> m [LogLine]
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runWriterLoggingT(m))  #495 (line in Coconut source)


# Logging, with where it was called from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterLoggingT)  #491 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def _caller() -> SrcLoc:  #501 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(defaultLoc, ident, _called_from("prelude.Control.Monad.Logger"))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caller)  #501 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def logDebug(msg: str) -> T.Any:  #504 (line in Coconut source)
    """
    logDebug :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), msg)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebug)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def logInfo(msg: str) -> T.Any:  #511 (line in Coconut source)
    """
    logInfo :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), msg)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfo)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def logWarn(msg: str) -> T.Any:  #518 (line in Coconut source)
    """
    logWarn :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), msg)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarn)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def logError(msg: str) -> T.Any:  #525 (line in Coconut source)
    """
    logError :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), msg)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logError)  #525 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def logOther(level: str, msg: str) -> T.Any:  #532 (line in Coconut source)
    """
    logOther :: (HasCallStack, MonadLogger m) => Text -> Text -> m ()
    -- with the name of a level of your own
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), msg)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOther)  #532 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def logDebugSH(x: T.Any) -> T.Any:  #540 (line in Coconut source)
    """
    logDebugSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), show(x))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugSH)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def logInfoSH(x: T.Any) -> T.Any:  #547 (line in Coconut source)
    """
    logInfoSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), show(x))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoSH)  #547 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def logWarnSH(x: T.Any) -> T.Any:  #554 (line in Coconut source)
    """
    logWarnSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), show(x))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnSH)  #554 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def logErrorSH(x: T.Any) -> T.Any:  #561 (line in Coconut source)
    """
    logErrorSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), show(x))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorSH)  #561 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def logOtherSH(level: str, x: T.Any) -> T.Any:  #568 (line in Coconut source)
    """
    logOtherSH :: (HasCallStack, MonadLogger m, Show a) => Text -> a -> m ()
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), show(x))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherSH)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def logDebugS(source: LogSource, msg: str) -> T.Any:  #575 (line in Coconut source)
    """
    logDebugS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelDebug(), msg)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugS)  #575 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def logInfoS(source: LogSource, msg: str) -> T.Any:  #582 (line in Coconut source)
    """
    logInfoS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelInfo(), msg)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoS)  #582 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def logWarnS(source: LogSource, msg: str) -> T.Any:  #589 (line in Coconut source)
    """
    logWarnS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelWarn(), msg)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnS)  #589 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def logErrorS(source: LogSource, msg: str) -> T.Any:  #596 (line in Coconut source)
    """
    logErrorS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #599 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelError(), msg)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorS)  #596 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def logOtherS(source: LogSource, level: str, msg: str) -> T.Any:  #603 (line in Coconut source)
    """
    logOtherS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> Text -> m ()
    """  #606 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelOther(level), msg)  #607 (line in Coconut source)


# Without:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherS)  #603 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def logWithoutLoc(source: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #613 (line in Coconut source)
    """
    logWithoutLoc :: (MonadLogger m, ToLogStr msg) => LogSource -> LogLevel -> msg -> m ()
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(defaultLoc, source, level, msg)  #617 (line in Coconut source)


#: logOtherNS :: MonadLogger m => LogSource -> LogLevel -> Text -> m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWithoutLoc)  #613 (line in Coconut source)


logOtherNS = logWithoutLoc  #621 (line in Coconut source)
#: logOtherN :: MonadLogger m => LogLevel -> Text -> m ()
logOtherN = _coconut_partial(logWithoutLoc, "")  #623 (line in Coconut source)

#: logDebugN :: MonadLogger m => Text -> m ()
logDebugN = _coconut_partial(logOtherN, LevelDebug())  #626 (line in Coconut source)

#: logInfoN :: MonadLogger m => Text -> m ()
logInfoN = _coconut_partial(logOtherN, LevelInfo())  #629 (line in Coconut source)

#: logWarnN :: MonadLogger m => Text -> m ()
logWarnN = _coconut_partial(logOtherN, LevelWarn())  #632 (line in Coconut source)

#: logErrorN :: MonadLogger m => Text -> m ()
logErrorN = _coconut_partial(logOtherN, LevelError())  #635 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def logDebugNS(source: LogSource, msg: str) -> T.Any:  #638 (line in Coconut source)
    """
    logDebugNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelDebug(), msg)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugNS)  #638 (line in Coconut source)


@_coconut_tco  #645 (line in Coconut source)
def logInfoNS(source: LogSource, msg: str) -> T.Any:  #645 (line in Coconut source)
    """
    logInfoNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelInfo(), msg)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoNS)  #645 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def logWarnNS(source: LogSource, msg: str) -> T.Any:  #652 (line in Coconut source)
    """
    logWarnNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelWarn(), msg)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnNS)  #652 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def logErrorNS(source: LogSource, msg: str) -> T.Any:  #659 (line in Coconut source)
    """
    logErrorNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #662 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelError(), msg)  #663 (line in Coconut source)


# With where a CallStack says:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorNS)  #659 (line in Coconut source)


def _stack_location(stack: CallStack) -> SrcLoc:  #669 (line in Coconut source)
    return next((loc for _, loc in stack.calls), defaultLoc)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack_location)  #669 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def logOtherCS(stack: CallStack, level: LogLevel, msg: str) -> T.Any:  #672 (line in Coconut source)
    """
    logOtherCS :: MonadLogger m => CallStack -> LogLevel -> Text -> m ()
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_stack_location(stack), "", level, msg)  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherCS)  #672 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def logDebugCS(stack: CallStack, msg: str) -> T.Any:  #679 (line in Coconut source)
    """
    logDebugCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelDebug(), msg)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugCS)  #679 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def logInfoCS(stack: CallStack, msg: str) -> T.Any:  #686 (line in Coconut source)
    """
    logInfoCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelInfo(), msg)  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoCS)  #686 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def logWarnCS(stack: CallStack, msg: str) -> T.Any:  #693 (line in Coconut source)
    """
    logWarnCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #696 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelWarn(), msg)  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnCS)  #693 (line in Coconut source)


@_coconut_tco  #700 (line in Coconut source)
def logErrorCS(stack: CallStack, msg: str) -> T.Any:  #700 (line in Coconut source)
    """
    logErrorCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #703 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelError(), msg)  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorCS)  #700 (line in Coconut source)


__all__ = [  #707 (line in Coconut source)
    "LevelDebug",  #708 (line in Coconut source)
    "LevelInfo",  #709 (line in Coconut source)
    "LevelWarn",  #710 (line in Coconut source)
    "LevelError",  #711 (line in Coconut source)
    "LevelOther",  #712 (line in Coconut source)
    "LogSource",  #713 (line in Coconut source)
    "LogStr",  #714 (line in Coconut source)
    "LogLine",  #715 (line in Coconut source)
    "LogFunc",  #716 (line in Coconut source)
    "logInfo",  #717 (line in Coconut source)
    "LogLevel",  #718 (line in Coconut source)
    "Loc",  #719 (line in Coconut source)
    "defaultLoc",  #720 (line in Coconut source)
    "toLogStr",  #721 (line in Coconut source)
    "fromLogStr",  #722 (line in Coconut source)
    "defaultLogStr",  #723 (line in Coconut source)
    "defaultOutput",  #724 (line in Coconut source)
    "MonadLogger",  #725 (line in Coconut source)
    "MonadLoggerIO",  #726 (line in Coconut source)
    "monadLoggerLog",  #727 (line in Coconut source)
    "askLoggerIO",  #728 (line in Coconut source)
    "LoggingT",  #729 (line in Coconut source)
    "asLoggingT",  #730 (line in Coconut source)
    "loggingT",  #731 (line in Coconut source)
    "runLoggingT",  #732 (line in Coconut source)
    "mapLoggingT",  #733 (line in Coconut source)
    "filterLogger",  #734 (line in Coconut source)
    "runStderrLoggingT",  #735 (line in Coconut source)
    "runStdoutLoggingT",  #736 (line in Coconut source)
    "runFileLoggingT",  #737 (line in Coconut source)
    "runChanLoggingT",  #738 (line in Coconut source)
    "unChanLoggingT",  #739 (line in Coconut source)
    "withChannelLogger",  #740 (line in Coconut source)
    "NoLoggingT",  #741 (line in Coconut source)
    "asNoLoggingT",  #742 (line in Coconut source)
    "noLoggingT",  #743 (line in Coconut source)
    "runNoLoggingT",  #744 (line in Coconut source)
    "mapNoLoggingT",  #745 (line in Coconut source)
    "WriterLoggingT",  #746 (line in Coconut source)
    "asWriterLoggingT",  #747 (line in Coconut source)
    "unWriterLoggingT",  #748 (line in Coconut source)
    "runWriterLoggingT",  #749 (line in Coconut source)
    "execWriterLoggingT",  #750 (line in Coconut source)
    "logDebug",  #751 (line in Coconut source)
    "logWarn",  #752 (line in Coconut source)
    "logError",  #753 (line in Coconut source)
    "logOther",  #754 (line in Coconut source)
    "logDebugSH",  #755 (line in Coconut source)
    "logInfoSH",  #756 (line in Coconut source)
    "logWarnSH",  #757 (line in Coconut source)
    "logErrorSH",  #758 (line in Coconut source)
    "logOtherSH",  #759 (line in Coconut source)
    "logDebugS",  #760 (line in Coconut source)
    "logInfoS",  #761 (line in Coconut source)
    "logWarnS",  #762 (line in Coconut source)
    "logErrorS",  #763 (line in Coconut source)
    "logOtherS",  #764 (line in Coconut source)
    "logWithoutLoc",  #765 (line in Coconut source)
    "logOtherNS",  #766 (line in Coconut source)
    "logOtherN",  #767 (line in Coconut source)
    "logDebugN",  #768 (line in Coconut source)
    "logInfoN",  #769 (line in Coconut source)
    "logWarnN",  #770 (line in Coconut source)
    "logErrorN",  #771 (line in Coconut source)
    "logDebugNS",  #772 (line in Coconut source)
    "logInfoNS",  #773 (line in Coconut source)
    "logWarnNS",  #774 (line in Coconut source)
    "logErrorNS",  #775 (line in Coconut source)
    "logOtherCS",  #776 (line in Coconut source)
    "logDebugCS",  #777 (line in Coconut source)
    "logInfoCS",  #778 (line in Coconut source)
    "logWarnCS",  #779 (line in Coconut source)
    "logErrorCS"]  #780 (line in Coconut source)
