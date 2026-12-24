#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3849a003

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
from prelude.base.classes import asActionOf  #27 (line in Coconut source)
from prelude.base.classes import bind  #27 (line in Coconut source)
from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.classes import liftIO  #27 (line in Coconut source)
from prelude.base.classes import noInstance  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.classes import seqM  #27 (line in Coconut source)
from prelude.base.deriving import deriving  #37 (line in Coconut source)
from prelude.base.deriving import Ord  #37 (line in Coconut source)
from prelude.base.deriving import Read  #37 (line in Coconut source)
from prelude.base.instances import defines  #38 (line in Coconut source)
from prelude.base.instances import method  #38 (line in Coconut source)
from prelude.base.io import IO  #39 (line in Coconut source)
from prelude.base.show import show  #40 (line in Coconut source)
from prelude.base.types import Unit  #41 (line in Coconut source)
from prelude.base.types import maybe  #41 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #42 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #42 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import TBChan  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import isFullTBChan  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import newTBChanIO  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import tryReadTBChan  #43 (line in Coconut source)
from prelude.Control.Concurrent.STM.TBChan import writeTBChan  #43 (line in Coconut source)
from prelude.Control.Exception import bracket  #46 (line in Coconut source)
from prelude.Control.Monad import forever  #47 (line in Coconut source)
from prelude.Control.Monad import when  #47 (line in Coconut source)
from prelude.Control.Monad.Catch import onException  #48 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #49 (line in Coconut source)
from prelude.Control.Monad.Newtype import TransNewtype  #50 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #51 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #52 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #53 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #53 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #54 (line in Coconut source)
from prelude.Data.DList import DList  #55 (line in Coconut source)
from prelude.Data.DList import singleton  #55 (line in Coconut source)
from prelude.Data.DList import toList  #55 (line in Coconut source)
from prelude.GHC.Stack import CallStack  #56 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #56 (line in Coconut source)
from prelude.GHC.Stack import _called_from  #56 (line in Coconut source)
from prelude.System.IO import AppendMode  #57 (line in Coconut source)
from prelude.System.IO import Handle  #57 (line in Coconut source)
from prelude.System.IO import LineBuffering  #57 (line in Coconut source)
from prelude.System.IO import hClose  #57 (line in Coconut source)
from prelude.System.IO import hPutStr  #57 (line in Coconut source)
from prelude.System.IO import hSetBuffering  #57 (line in Coconut source)
from prelude.System.IO import openFile  #57 (line in Coconut source)
from prelude.System.IO import stderr  #57 (line in Coconut source)
from prelude.System.IO import stdout  #57 (line in Coconut source)


# Messages:


@deriving(Ord, Read)  #73 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LogLevel'))  #74 (line in Coconut source)
class _coconut_union_LogLevel(_coconut.union_base):  #74 (line in Coconut source)
    """
    data LogLevel = LevelDebug | LevelInfo | LevelWarn | LevelError | LevelOther Text
    """  #77 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LevelDebug], _coconut.typing.Type[LevelInfo], _coconut.typing.Type[LevelWarn], _coconut.typing.Type[LevelError], _coconut.typing.Type[LevelOther]], ...]]'  #74 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LogLevel]]'  #74 (line in Coconut source)
    else:  #74 (line in Coconut source)
        _coconut_union_variants = ('LevelDebug', 'LevelInfo', 'LevelWarn', 'LevelError', 'LevelOther')  #74 (line in Coconut source)
class LevelDebug(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelDebug", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class LevelInfo(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelInfo", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class LevelWarn(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelWarn", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

class LevelError(_coconut_union_LogLevel, _coconut.collections.namedtuple("LevelError", ()), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ()  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

class LevelOther(_coconut_union_LogLevel, _coconut.typing.NamedTuple("LevelOther", [("name", 'str')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('name',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        name: str  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #82 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    LogLevel = LevelDebug | LevelInfo | LevelWarn | LevelError | LevelOther  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _coconut_union_LogLevel.__union_variants__ = (LevelDebug, LevelInfo, LevelWarn, LevelError, LevelOther)  #74 (line in Coconut source)
    _coconut_union_LogLevel.__union__ = _coconut_union_LogLevel  #74 (line in Coconut source)
    LogLevel = _coconut_union_LogLevel  #74 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    LogSource = _coconut.TypeAliasType("LogSource", 'str')  # type: _coconut.typing.TypeAlias  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    LogSource = _coconut_type_alias('LogSource', 'str', _coconut.globals())  #85 (line in Coconut source)

if TYPE_CHECKING:  #86 (line in Coconut source)
    LogStr = _coconut.TypeAliasType("LogStr", 'str')  # type: _coconut.typing.TypeAlias  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    LogStr = _coconut_type_alias('LogStr', 'str', _coconut.globals())  #86 (line in Coconut source)


#: -- where a message was logged (Haskell's Loc also has a package and columns)
Loc = SrcLoc  #89 (line in Coconut source)
if TYPE_CHECKING:  #90 (line in Coconut source)
    LogLine = _coconut.TypeAliasType("LogLine", '(_coconut.typing.Tuple[SrcLoc, LogSource, LogLevel, LogStr])')  # type: _coconut.typing.TypeAlias  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    LogLine = _coconut_type_alias('LogLine', '(_coconut.typing.Tuple[SrcLoc, LogSource, LogLevel, LogStr])', _coconut.globals())  #90 (line in Coconut source)

if TYPE_CHECKING:  #91 (line in Coconut source)
    LogFunc = _coconut.TypeAliasType("LogFunc", '_coconut.typing.Callable[[SrcLoc, LogSource, LogLevel, LogStr], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    LogFunc = _coconut_type_alias('LogFunc', '_coconut.typing.Callable[[SrcLoc, LogSource, LogLevel, LogStr], IO[Unit]]', _coconut.globals())  #91 (line in Coconut source)


#: defaultLoc :: Loc
#: -- the location of a message that doesn't say where it's from
defaultLoc = SrcLoc("<unknown>", "<unknown>", 0)  #95 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def toLogStr(msg: T.Any) -> str:  #98 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- overridden by the __toLogStr__ method
    """  #98 (line in Coconut source)

        _coconut_case_msg_0 = msg  #104 (line in Coconut source)
        if (defines)(_coconut_case_msg_0, "__toLogStr__"):  #104 (line in Coconut source)
            return method(_coconut_case_msg_0, "__toLogStr__")()  #104 (line in Coconut source)
        if _coconut.isinstance(msg, str):  #105 (line in Coconut source)
            _coconut_case_msg_1 = _coconut_sentinel  #105 (line in Coconut source)
            return str(_coconut_case_msg_1)  #105 (line in Coconut source)
        _coconut_case_item_0 = msg  #106 (line in Coconut source)
        if _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_msg_2 = _coconut_sentinel  #106 (line in Coconut source)
            return _coconut_case_msg_2.decode(errors="replace")  #106 (line in Coconut source)
        _coconut_case_item_1 = msg  #107 (line in Coconut source)
        if _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_msg_3 = _coconut_sentinel  #107 (line in Coconut source)
            return show(_coconut_case_msg_3)  #107 (line in Coconut source)
        _coconut_case_msg_4 = _coconut_sentinel  #108 (line in Coconut source)
        return noInstance("ToLogStr", _coconut_case_msg_4)  #108 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 msg', {"msg": 'T.Any', "return": 'str'})  #102 (line in Coconut source)
    def toLogStr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- overridden by the __toLogStr__ method
    """  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #104 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_0  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #104 (line in Coconut source)
                if (defines)(msg, "__toLogStr__"):  #104 (line in Coconut source)

                    return _coconut_tail_call_of(method(msg, "__toLogStr__"))()  #104 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_0 = False  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #105 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_1  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #105 (line in Coconut source)

                return str(msg)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (bytes, bytearray)):  #106 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_2  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #106 (line in Coconut source)

                return _coconut_tail_call_of(msg.decode)(errors="replace")  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, float)):  #107 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_3  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #107 (line in Coconut source)

                return _coconut_tail_call_of(show)(msg)  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #108 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_4  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #108 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToLogStr", msg)  #108 (line in Coconut source)



        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLogStr:', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




@_coconut_tco  #111 (line in Coconut source)
def fromLogStr(msg: LogStr) -> bytes:  #111 (line in Coconut source)
    """
    fromLogStr :: LogStr -> ByteString
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(msg.encode)()  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLogStr)  #111 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    def _level_name(level: LogLevel) -> str:  #118 (line in Coconut source)

        if _coconut.isinstance(level, LevelOther):  #120 (line in Coconut source)
            name = level.name  #120 (line in Coconut source)
            return name  #120 (line in Coconut source)
        return type(level).__name__[len("Level"):]  #121 (line in Coconut source)


else:  #118 (line in Coconut source)
    @_coconut_match_params('0 level', {"level": 'LogLevel', "return": 'str'})  #118 (line in Coconut source)
    def _level_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, LevelOther):  #120 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, LevelOther, 'LevelOther', 1)  #120 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                name = _coconut_match_set_name_name  #120 (line in Coconut source)

                return name  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("level" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("level")  #121 (line in Coconut source)
                _coconut_match_set_name_level = _coconut_match_temp_7  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                level = _coconut_match_set_name_level  #121 (line in Coconut source)

                return type(level).__name__[len("Level"):]  #121 (line in Coconut source)



        if _coconut_match_check_1 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _level_name:', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




def defaultLogStr(  #124 (line in Coconut source)
    loc: SrcLoc,  #125 (line in Coconut source)
    source: LogSource,  #126 (line in Coconut source)
    level: LogLevel,  #127 (line in Coconut source)
    msg: LogStr  #128 (line in Coconut source)
    ) -> LogStr:  #129 (line in Coconut source)
    """
    defaultLogStr :: Loc -> LogSource -> LogLevel -> LogStr -> LogStr
    -- "[Info#source] message @(module file:line)" and a newline
    """  #133 (line in Coconut source)
    _coconut_where_origin_0 = "#" + source if source else ""  #135 (line in Coconut source)
    _coconut_where_place_0 = (  #136 (line in Coconut source)
        ""  #137 (line in Coconut source)
        if loc == defaultLoc  #138 (line in Coconut source)
        else f" @({loc.srcLocModule} {loc.srcLocFile}:{loc.srcLocStartLine})")  #139 (line in Coconut source)


    return f"[{_level_name(level)}{_coconut_where_origin_0}] {msg}{_coconut_where_place_0}\n"  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultLogStr)  #124 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def defaultOutput(  #143 (line in Coconut source)
    h: Handle,  #144 (line in Coconut source)
    loc: SrcLoc,  #145 (line in Coconut source)
    source: LogSource,  #146 (line in Coconut source)
    level: LogLevel,  #147 (line in Coconut source)
    msg: LogStr  #148 (line in Coconut source)
    ) -> IO[Unit]:  #149 (line in Coconut source)
    """
    defaultOutput :: Handle -> Loc -> LogSource -> LogLevel -> LogStr -> IO ()
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, defaultLogStr(loc, source, level, msg))  #153 (line in Coconut source)


# The classes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultOutput)  #143 (line in Coconut source)


class MonadLogger(T.Protocol):  #159 (line in Coconut source)
    """
    class Monad m => MonadLogger m where
        monadLoggerLog :: ToLogStr msg => Loc -> LogSource -> LogLevel -> msg -> m ()
    -- a transformer without the method logs in its inner monad
    """  #164 (line in Coconut source)
    @staticmethod  #165 (line in Coconut source)
    def __monadLoggerLog__(  #166 (line in Coconut source)
        loc: SrcLoc,  #167 (line in Coconut source)
        source: LogSource,  #168 (line in Coconut source)
        level: LogLevel,  #169 (line in Coconut source)
        msg: LogStr, /  #170 (line in Coconut source)
        ) -> T.Any:  #172 (line in Coconut source)
        ...  #166 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #166 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #166 (line in Coconut source)

class MonadLoggerIO(MonadLogger, T.Protocol):  #175 (line in Coconut source)
    """
    class (MonadLogger m, MonadIO m) => MonadLoggerIO m where
        askLoggerIO :: m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
    """  #179 (line in Coconut source)
    @staticmethod  #180 (line in Coconut source)
    def __askLoggerIO__() -> T.Any:  #181 (line in Coconut source)
        ...  #181 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #181 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #181 (line in Coconut source)

if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def _log_at(line: LogLine, example: T.Any) -> T.Any:  #184 (line in Coconut source)

        _coconut_case_example_0 = example  #186 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__monadLoggerLog__"):  #188 (line in Coconut source)
            return method(_coconut_case_example_0, "__monadLoggerLog__")(*line)  #189 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #190 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #190 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #190 (line in Coconut source)
                monadLoggerLog(*line))  #191 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #193 (line in Coconut source)
        return noInstance("MonadLogger", _coconut_case_example_2)  #193 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 line, example', {"line": 'LogLine', "example": 'T.Any', "return": 'T.Any'})  #185 (line in Coconut source)
    def _log_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
        if not _coconut_match_check_2:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #186 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #186 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_8  #186 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_9  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_2 = True  #186 (line in Coconut source)
            if _coconut_match_check_2:  #186 (line in Coconut source)
                line = _coconut_match_set_name_line  #186 (line in Coconut source)
                example = _coconut_match_set_name_example  #186 (line in Coconut source)
                if (defines)(example, "__monadLoggerLog__"):  #188 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__monadLoggerLog__"))(*line)  #189 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_2 = False  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #190 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #190 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_10  #190 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_11  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                line = _coconut_match_set_name_line  #190 (line in Coconut source)
                example = _coconut_match_set_name_example  #190 (line in Coconut source)
                if (defines)(example, "__lift__"):  #190 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #190 (line in Coconut source)
                        monadLoggerLog(*line))  #191 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_2 = False  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #193 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_12  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                example = _coconut_match_set_name_example  #193 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLogger", example)  #193 (line in Coconut source)



        if _coconut_match_check_2 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_at:', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




@_coconut_tco  #196 (line in Coconut source)
def monadLoggerLog(  #196 (line in Coconut source)
    loc: SrcLoc,  #197 (line in Coconut source)
    source: LogSource,  #198 (line in Coconut source)
    level: LogLevel,  #199 (line in Coconut source)
    msg: T.Any  #200 (line in Coconut source)
    ) -> T.Any:  #201 (line in Coconut source)
    """
    monadLoggerLog :: (MonadLogger m, ToLogStr msg) => Loc -> LogSource -> LogLevel -> msg -> m ()
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("monadLoggerLog", _coconut_partial(_log_at, (loc, source, level, toLogStr(msg))))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadLoggerLog)  #196 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _ask_logger_at(example: T.Any) -> T.Any:  #208 (line in Coconut source)

        _coconut_case_example_3 = example  #210 (line in Coconut source)
        if (defines)(_coconut_case_example_3, "__askLoggerIO__"):  #211 (line in Coconut source)
            return method(_coconut_case_example_3, "__askLoggerIO__")()  #212 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #213 (line in Coconut source)
        if (defines)(_coconut_case_example_4, "__lift__"):  #213 (line in Coconut source)
            return method(_coconut_case_example_4, "__lift__")(  #213 (line in Coconut source)
                askLoggerIO)  #214 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #216 (line in Coconut source)
        return noInstance("MonadLoggerIO", _coconut_case_example_5)  #216 (line in Coconut source)


#: askLoggerIO :: MonadLoggerIO m => m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
#: -- how messages are logged here, for logging from IO (or another thread)
else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #209 (line in Coconut source)
    def _ask_logger_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_3:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #210 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_3 = True  #210 (line in Coconut source)
            if _coconut_match_check_3:  #210 (line in Coconut source)
                example = _coconut_match_set_name_example  #210 (line in Coconut source)
                if (defines)(example, "__askLoggerIO__"):  #211 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__askLoggerIO__"))()  #212 (line in Coconut source)
                else:  #211 (line in Coconut source)
                    _coconut_match_check_3 = False  #210 (line in Coconut source)

        if not _coconut_match_check_3:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #213 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_14  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_3 = True  #213 (line in Coconut source)
            if _coconut_match_check_3:  #213 (line in Coconut source)
                example = _coconut_match_set_name_example  #213 (line in Coconut source)
                if (defines)(example, "__lift__"):  #213 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #213 (line in Coconut source)
                        askLoggerIO)  #214 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    _coconut_match_check_3 = False  #213 (line in Coconut source)

        if not _coconut_match_check_3:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #216 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_15  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_3 = True  #216 (line in Coconut source)
            if _coconut_match_check_3:  #216 (line in Coconut source)
                example = _coconut_match_set_name_example  #216 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLoggerIO", example)  #216 (line in Coconut source)





        if _coconut_match_check_3 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ask_logger_at:', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




askLoggerIO: T.Any = ByType("askLoggerIO", _ask_logger_at)  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)


# LoggingT:


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #227 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #227 (line in Coconut source)
if TYPE_CHECKING:  #227 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.typing.Tuple['ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #227 (line in Coconut source)
        __match_args__ = ('reader',)  #227 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #227 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #227 (line in Coconut source)
        @_coconut.property  #227 (line in Coconut source)
        def reader(self) -> 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #227 (line in Coconut source)
            raise _coconut.NotImplementedError()  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.typing.NamedTuple("LoggingT", [("reader", 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #227 (line in Coconut source)
        __slots__ = ()  #227 (line in Coconut source)
class LoggingT(_coconut_data_fields_LoggingT[_coconut_typevar_M_0, _coconut_typevar_A_0], TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #227 (line in Coconut source)
    """
    newtype LoggingT m a = LoggingT { runLoggingT :: (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a }
    -- a Monad, MonadTrans, MonadIO, MonadUnliftIO, and Alternative; get, ask,
    --  catch, etc. work in it if they do in m (loggingT makes one from a
    --  function)
    """  #233 (line in Coconut source)

    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('reader',)  #227 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        reader: ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

    @staticmethod  #235 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def __monadLoggerLog__(  #236 (line in Coconut source)
        loc: SrcLoc,  #237 (line in Coconut source)
        source: LogSource,  #238 (line in Coconut source)
        level: LogLevel,  #239 (line in Coconut source)
        msg: LogStr  #240 (line in Coconut source)
        ) -> LoggingT:  #241 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(lambda logger: liftIO(logger(loc, source, level, msg)))  #242 (line in Coconut source)


    @staticmethod  #244 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def __askLoggerIO__() -> LoggingT:  #245 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(pure)  #245 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #245 (line in Coconut source)

_nullLoggingT: LoggingT = LoggingT.__pure__(None)  #248 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #248 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def asLoggingT(m: T.Any) -> LoggingT:  #251 (line in Coconut source)
    """
    asLoggingT :: LoggingT m a -> LoggingT m a
    -- resolves placeholders like pure(x), lift(m), and logInfo(msg) to LoggingT
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullLoggingT)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLoggingT)  #251 (line in Coconut source)


def loggingT(func: _coconut.typing.Callable[[LogFunc], T.Any]) -> LoggingT:  #259 (line in Coconut source)
    """
    LoggingT :: ((Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a) -> LoggingT m a
    """  #262 (line in Coconut source)
    return LoggingT(ReaderT(func))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loggingT)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def runLoggingT(m: T.Any, logger: LogFunc) -> T.Any:  #266 (line in Coconut source)
    """
    runLoggingT :: LoggingT m a -> (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a
    -- logger logs each message
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asLoggingT(m).reader, logger)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLoggingT)  #266 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def mapLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> LoggingT:  #274 (line in Coconut source)
    """
    mapLoggingT :: (m a -> n b) -> LoggingT m a -> LoggingT n b
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: func(runLoggingT(m, logger)))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapLoggingT)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def filterLogger(pred: _coconut.typing.Callable[[LogSource, LogLevel], bool], m: T.Any) -> LoggingT:  #281 (line in Coconut source)
    """
    filterLogger :: (LogSource -> LogLevel -> Bool) -> LoggingT m a -> LoggingT m a
    -- only logs the messages whose source and level satisfy pred
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: runLoggingT(  #286 (line in Coconut source)
        m,  #287 (line in Coconut source)
        lambda loc, source, level, msg: when(  #288 (line in Coconut source)
            pred(source, level), logger(loc, source, level, msg))))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterLogger)  #281 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def runStderrLoggingT(m: T.Any) -> T.Any:  #294 (line in Coconut source)
    """
    runStderrLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stderr))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStderrLoggingT)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def runStdoutLoggingT(m: T.Any) -> T.Any:  #301 (line in Coconut source)
    """
    runStdoutLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stdout))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStdoutLoggingT)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def runFileLoggingT(path: str, m: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    runFileLoggingT :: MonadBaseControl IO m => FilePath -> LoggingT m a -> m a
    -- appends to a file
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: bracket(  #313 (line in Coconut source)
        openFile(path, AppendMode()),  #314 (line in Coconut source)
        hClose,  #315 (line in Coconut source)
        lambda h: (seqM)(hSetBuffering(h, LineBuffering()), run(  #316 (line in Coconut source)
            runLoggingT(m, _coconut_partial(defaultOutput, h))))))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFileLoggingT)  #308 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def runChanLoggingT(chan: Chan[LogLine], m: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    runChanLoggingT :: MonadIO m => Chan LogLine -> LoggingT m a -> m a
    -- writes the messages to a channel, for unChanLoggingT to log in another
    --  thread
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, lambda *line: writeChan(chan, line))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runChanLoggingT)  #322 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def unChanLoggingT(chan: Chan[LogLine]) -> T.Any:  #331 (line in Coconut source)
    """
    unChanLoggingT :: (MonadLogger m, MonadIO m) => Chan LogLine -> m void
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(forever)((bind)(liftIO(readChan(chan)), (lambda line: monadLoggerLog(*line))))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unChanLoggingT)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def withChannelLogger(size: int, m: T.Any) -> LoggingT:  #338 (line in Coconut source)
    """
    withChannelLogger :: (MonadBaseControl IO m, MonadIO m) => Int -> LoggingT m a -> LoggingT m a
    -- keeps the last size messages, and only logs them if m throws an
    --  exception
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: (bind)(liftIO(newTBChanIO(size)),  #344 (line in Coconut source)
        (lambda chan:  #345 (line in Coconut source)
        (onException)(  #347 (line in Coconut source)
        runLoggingT(  #345 (line in Coconut source)
            m, lambda *line: _keep_last(chan, logger(*line))),  #346 (line in Coconut source)
        liftIO(_dump(chan))))))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withChannelLogger)  #338 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _keep_last(chan: TBChan[T.Any], action: IO[T.Any]) -> IO[Unit]:  #351 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #352 (line in Coconut source)
        (seqM)(  #354 (line in Coconut source)
        ((bind)(isFullTBChan(chan), (lambda is_full: when(is_full, tryReadTBChan(chan))))),  #353 (line in Coconut source)
        writeTBChan(chan, action)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_last)  #351 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _dump(chan: TBChan[IO[T.Any]]) -> IO[Unit]:  #358 (line in Coconut source)
    """Runs the actions that are in chan."""  #359 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(tryReadTBChan(chan)), _coconut_lambda_partial(maybe,  #360 (line in Coconut source)
        IO.__pure__(()), lambda action: (seqM)(action, _dump(chan))))  #361 (line in Coconut source)


# NoLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dump)  #358 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #368 (line in Coconut source)
if TYPE_CHECKING:  #368 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.Tuple['IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #368 (line in Coconut source)
        __match_args__ = ('logging',)  #368 (line in Coconut source)
        def __new__(cls, logging: 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]'):  #368 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #368 (line in Coconut source)
        @_coconut.property  #368 (line in Coconut source)
        def logging(self) -> 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]':  #368 (line in Coconut source)
            raise _coconut.NotImplementedError()  #368 (line in Coconut source)
else:  #368 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.NamedTuple("NoLoggingT", [("logging", 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #368 (line in Coconut source)
        __slots__ = ()  #368 (line in Coconut source)
class NoLoggingT(_coconut_data_fields_NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1], TransNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #368 (line in Coconut source)
    """
    newtype NoLoggingT m a = NoLoggingT { runNoLoggingT :: m a }
    -- throws messages away
    """  #372 (line in Coconut source)

    __slots__ = ()  #368 (line in Coconut source)
    _coconut_is_data = True  #368 (line in Coconut source)
    __match_args__ = ('logging',)  #368 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #368 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #368 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #368 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #368 (line in Coconut source)
    def __eq__(self, other):  #368 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #368 (line in Coconut source)
    def __hash__(self):  #368 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #368 (line in Coconut source)
    if not TYPE_CHECKING:  #368 (line in Coconut source)
        logging: IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]  #368 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #368 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #368 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #368 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #368 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #368 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logging,) = _coconut.data_field_getters(1)  #368 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #368 (line in Coconut source)

    @staticmethod  #374 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def __monadLoggerLog__(  #375 (line in Coconut source)
        loc: SrcLoc,  #376 (line in Coconut source)
        source: LogSource,  #377 (line in Coconut source)
        level: LogLevel,  #378 (line in Coconut source)
        msg: LogStr  #379 (line in Coconut source)
        ) -> NoLoggingT:  #380 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(()))  #381 (line in Coconut source)


    @staticmethod  #383 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def __askLoggerIO__() -> NoLoggingT:  #384 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(_no_logger))  #384 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logging',))  #384 (line in Coconut source)

_nullNoLoggingT: NoLoggingT = NoLoggingT.__pure__(None)  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _no_logger(  #390 (line in Coconut source)
    loc: SrcLoc,  #391 (line in Coconut source)
    source: LogSource,  #392 (line in Coconut source)
    level: LogLevel,  #393 (line in Coconut source)
    msg: LogStr  #394 (line in Coconut source)
    ) -> IO[Unit]:  #395 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_logger)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def asNoLoggingT(m: T.Any) -> NoLoggingT:  #398 (line in Coconut source)
    """
    asNoLoggingT :: NoLoggingT m a -> NoLoggingT m a
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullNoLoggingT)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asNoLoggingT)  #398 (line in Coconut source)


def noLoggingT(m: T.Any) -> NoLoggingT:  #405 (line in Coconut source)
    """
    NoLoggingT :: m a -> NoLoggingT m a
    """  #408 (line in Coconut source)
    return NoLoggingT(IdentityT(m))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLoggingT)  #405 (line in Coconut source)


def runNoLoggingT(m: T.Any) -> T.Any:  #412 (line in Coconut source)
    """
    runNoLoggingT :: NoLoggingT m a -> m a
    """  #415 (line in Coconut source)
    return asNoLoggingT(m).logging.runIdentityT  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNoLoggingT)  #412 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def mapNoLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> NoLoggingT:  #419 (line in Coconut source)
    """
    mapNoLoggingT :: (m a -> n b) -> NoLoggingT m a -> NoLoggingT n b
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(noLoggingT)(func(runNoLoggingT(m)))  #423 (line in Coconut source)


# WriterLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapNoLoggingT)  #419 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #429 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #429 (line in Coconut source)
if TYPE_CHECKING:  #429 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.typing.Tuple['WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #429 (line in Coconut source)
        __match_args__ = ('writer',)  #429 (line in Coconut source)
        def __new__(cls, writer: 'WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]'):  #429 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #429 (line in Coconut source)
        @_coconut.property  #429 (line in Coconut source)
        def writer(self) -> 'WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]':  #429 (line in Coconut source)
            raise _coconut.NotImplementedError()  #429 (line in Coconut source)
else:  #429 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.typing.NamedTuple("WriterLoggingT", [("writer", 'WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #429 (line in Coconut source)
        __slots__ = ()  #429 (line in Coconut source)
class WriterLoggingT(_coconut_data_fields_WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_A_2], TransNewtype[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #429 (line in Coconut source)
    """
    newtype WriterLoggingT m a = WriterLoggingT { unWriterLoggingT :: m (a, DList LogLine) }
    -- collects messages, for a program with no IO, or a test
    """  #433 (line in Coconut source)

    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ('writer',)  #429 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #429 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #429 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        writer: WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (writer,) = _coconut.data_field_getters(1)  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)

    @staticmethod  #435 (line in Coconut source)
    def __monadLoggerLog__(  #436 (line in Coconut source)
        loc: SrcLoc,  #437 (line in Coconut source)
        source: LogSource,  #438 (line in Coconut source)
        level: LogLevel,  #439 (line in Coconut source)
        msg: LogStr  #440 (line in Coconut source)
        ) -> WriterLoggingT:  #441 (line in Coconut source)
        return WriterLoggingT(WriterT.__writer__(((), singleton((loc, source, level, msg)))))  #442 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('writer',))  #442 (line in Coconut source)

_nullWriterLoggingT: WriterLoggingT = WriterLoggingT.__pure__(None)  #445 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def asWriterLoggingT(m: T.Any) -> WriterLoggingT:  #448 (line in Coconut source)
    """
    asWriterLoggingT :: WriterLoggingT m a -> WriterLoggingT m a
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullWriterLoggingT)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterLoggingT)  #448 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def unWriterLoggingT(m: T.Any) -> T.Any:  #455 (line in Coconut source)
    """
    unWriterLoggingT :: WriterLoggingT m a -> m (a, DList LogLine)
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(runWriterT)(asWriterLoggingT(m).writer)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unWriterLoggingT)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def runWriterLoggingT(m: T.Any) -> T.Any:  #462 (line in Coconut source)
    """
    runWriterLoggingT :: Functor m => WriterLoggingT m a -> m (a, [LogLine])
    -- the result, and the messages in order
    """  #466 (line in Coconut source)
    if TYPE_CHECKING:  #467 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #467 (line in Coconut source)
    else:  #467 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #467 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)
            _coconut_match_check_4 = False  #467 (line in Coconut source)
            if TYPE_CHECKING:  #467 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #467 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_sentinel  #467 (line in Coconut source)
                x = _coconut_sentinel  #467 (line in Coconut source)
                lines = _coconut_sentinel  #467 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #467 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
            if _coconut_match_args_len == 1:  #467 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #467 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #467 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16[0]  #467 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_16[1]  #467 (line in Coconut source)
                    if not _coconut_match_kwargs:  #467 (line in Coconut source)
                        _coconut_match_check_4 = True  #467 (line in Coconut source)
            if _coconut_match_check_4:  #467 (line in Coconut source)
                x = _coconut_match_set_name_x  #467 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #467 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #467 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'unWriterLoggingT(m) |> fmap$(def ((x, lines)) => (x, _lines(lines)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #467 (line in Coconut source)
            if _coconut_match_check_4 is False:  #467 (line in Coconut source)
                raise _coconut_FunctionMatchError('unWriterLoggingT(m) |> fmap$(def ((x, lines)) => (x, _lines(lines)))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
            return (x, _lines(lines))  #467 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), unWriterLoggingT(m))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterLoggingT)  #462 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def _lines(lines: T.Any) -> T.List[LogLine]:  #470 (line in Coconut source)
    if (isinstance)(lines, DList):  #471 (line in Coconut source)
        return _coconut_tail_call_of(toList)(lines)  #471 (line in Coconut source)
    return []  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #470 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def execWriterLoggingT(m: T.Any) -> T.Any:  #475 (line in Coconut source)
    """
    execWriterLoggingT :: Functor m => WriterLoggingT m a -> m [LogLine]
    """  #478 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runWriterLoggingT(m))  #479 (line in Coconut source)


# Logging, with where it was called from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterLoggingT)  #475 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def _caller() -> SrcLoc:  #485 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #485 (line in Coconut source)
        defaultLoc, ident, _called_from("prelude.Control.Monad.Logger"))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caller)  #485 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def logDebug(msg: str) -> T.Any:  #490 (line in Coconut source)
    """
    logDebug :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), msg)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebug)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def logInfo(msg: str) -> T.Any:  #497 (line in Coconut source)
    """
    logInfo :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), msg)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfo)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def logWarn(msg: str) -> T.Any:  #504 (line in Coconut source)
    """
    logWarn :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), msg)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarn)  #504 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def logError(msg: str) -> T.Any:  #511 (line in Coconut source)
    """
    logError :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), msg)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logError)  #511 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def logOther(level: str, msg: str) -> T.Any:  #518 (line in Coconut source)
    """
    logOther :: (HasCallStack, MonadLogger m) => Text -> Text -> m ()
    -- with the name of a level of your own
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), msg)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOther)  #518 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def logDebugSH(x: T.Any) -> T.Any:  #526 (line in Coconut source)
    """
    logDebugSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), show(x))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugSH)  #526 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def logInfoSH(x: T.Any) -> T.Any:  #533 (line in Coconut source)
    """
    logInfoSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #536 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), show(x))  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoSH)  #533 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def logWarnSH(x: T.Any) -> T.Any:  #540 (line in Coconut source)
    """
    logWarnSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), show(x))  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnSH)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def logErrorSH(x: T.Any) -> T.Any:  #547 (line in Coconut source)
    """
    logErrorSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), show(x))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorSH)  #547 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def logOtherSH(level: str, x: T.Any) -> T.Any:  #554 (line in Coconut source)
    """
    logOtherSH :: (HasCallStack, MonadLogger m, Show a) => Text -> a -> m ()
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), show(x))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherSH)  #554 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def logDebugS(source: LogSource, msg: str) -> T.Any:  #561 (line in Coconut source)
    """
    logDebugS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelDebug(), msg)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugS)  #561 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def logInfoS(source: LogSource, msg: str) -> T.Any:  #568 (line in Coconut source)
    """
    logInfoS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelInfo(), msg)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoS)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def logWarnS(source: LogSource, msg: str) -> T.Any:  #575 (line in Coconut source)
    """
    logWarnS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelWarn(), msg)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnS)  #575 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def logErrorS(source: LogSource, msg: str) -> T.Any:  #582 (line in Coconut source)
    """
    logErrorS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #585 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelError(), msg)  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorS)  #582 (line in Coconut source)


@_coconut_tco  #589 (line in Coconut source)
def logOtherS(source: LogSource, level: str, msg: str) -> T.Any:  #589 (line in Coconut source)
    """
    logOtherS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> Text -> m ()
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelOther(level), msg)  #593 (line in Coconut source)


# Without:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherS)  #589 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def logWithoutLoc(source: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #599 (line in Coconut source)
    """
    logWithoutLoc :: (MonadLogger m, ToLogStr msg) => LogSource -> LogLevel -> msg -> m ()
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(defaultLoc, source, level, msg)  #603 (line in Coconut source)


#: logOtherNS :: MonadLogger m => LogSource -> LogLevel -> Text -> m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWithoutLoc)  #599 (line in Coconut source)


logOtherNS = logWithoutLoc  #607 (line in Coconut source)
#: logOtherN :: MonadLogger m => LogLevel -> Text -> m ()
logOtherN = _coconut_partial(logWithoutLoc, "")  #609 (line in Coconut source)

#: logDebugN :: MonadLogger m => Text -> m ()
logDebugN = _coconut_partial(logOtherN, LevelDebug())  #612 (line in Coconut source)

#: logInfoN :: MonadLogger m => Text -> m ()
logInfoN = _coconut_partial(logOtherN, LevelInfo())  #615 (line in Coconut source)

#: logWarnN :: MonadLogger m => Text -> m ()
logWarnN = _coconut_partial(logOtherN, LevelWarn())  #618 (line in Coconut source)

#: logErrorN :: MonadLogger m => Text -> m ()
logErrorN = _coconut_partial(logOtherN, LevelError())  #621 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def logDebugNS(source: LogSource, msg: str) -> T.Any:  #624 (line in Coconut source)
    """
    logDebugNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelDebug(), msg)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugNS)  #624 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def logInfoNS(source: LogSource, msg: str) -> T.Any:  #631 (line in Coconut source)
    """
    logInfoNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelInfo(), msg)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoNS)  #631 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def logWarnNS(source: LogSource, msg: str) -> T.Any:  #638 (line in Coconut source)
    """
    logWarnNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelWarn(), msg)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnNS)  #638 (line in Coconut source)


@_coconut_tco  #645 (line in Coconut source)
def logErrorNS(source: LogSource, msg: str) -> T.Any:  #645 (line in Coconut source)
    """
    logErrorNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelError(), msg)  #649 (line in Coconut source)


# With where a CallStack says:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorNS)  #645 (line in Coconut source)


def _stack_location(stack: CallStack) -> SrcLoc:  #655 (line in Coconut source)
    return next(  #655 (line in Coconut source)
        (loc for _, loc in stack.calls), defaultLoc)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack_location)  #655 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def logOtherCS(stack: CallStack, level: LogLevel, msg: str) -> T.Any:  #660 (line in Coconut source)
    """
    logOtherCS :: MonadLogger m => CallStack -> LogLevel -> Text -> m ()
    """  #663 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_stack_location(stack), "", level, msg)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherCS)  #660 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def logDebugCS(stack: CallStack, msg: str) -> T.Any:  #667 (line in Coconut source)
    """
    logDebugCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #670 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelDebug(), msg)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugCS)  #667 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def logInfoCS(stack: CallStack, msg: str) -> T.Any:  #674 (line in Coconut source)
    """
    logInfoCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #677 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelInfo(), msg)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoCS)  #674 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def logWarnCS(stack: CallStack, msg: str) -> T.Any:  #681 (line in Coconut source)
    """
    logWarnCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelWarn(), msg)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnCS)  #681 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def logErrorCS(stack: CallStack, msg: str) -> T.Any:  #688 (line in Coconut source)
    """
    logErrorCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelError(), msg)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorCS)  #688 (line in Coconut source)


__all__ = [  #695 (line in Coconut source)
    "LevelDebug",  #696 (line in Coconut source)
    "LevelInfo",  #697 (line in Coconut source)
    "LevelWarn",  #698 (line in Coconut source)
    "LevelError",  #699 (line in Coconut source)
    "LevelOther",  #700 (line in Coconut source)
    "LogSource",  #701 (line in Coconut source)
    "LogStr",  #702 (line in Coconut source)
    "LogLine",  #703 (line in Coconut source)
    "LogFunc",  #704 (line in Coconut source)
    "logInfo",  #705 (line in Coconut source)
    "LogLevel",  #706 (line in Coconut source)
    "Loc",  #707 (line in Coconut source)
    "defaultLoc",  #708 (line in Coconut source)
    "toLogStr",  #709 (line in Coconut source)
    "fromLogStr",  #710 (line in Coconut source)
    "defaultLogStr",  #711 (line in Coconut source)
    "defaultOutput",  #712 (line in Coconut source)
    "MonadLogger",  #713 (line in Coconut source)
    "MonadLoggerIO",  #714 (line in Coconut source)
    "monadLoggerLog",  #715 (line in Coconut source)
    "askLoggerIO",  #716 (line in Coconut source)
    "LoggingT",  #717 (line in Coconut source)
    "asLoggingT",  #718 (line in Coconut source)
    "loggingT",  #719 (line in Coconut source)
    "runLoggingT",  #720 (line in Coconut source)
    "mapLoggingT",  #721 (line in Coconut source)
    "filterLogger",  #722 (line in Coconut source)
    "runStderrLoggingT",  #723 (line in Coconut source)
    "runStdoutLoggingT",  #724 (line in Coconut source)
    "runFileLoggingT",  #725 (line in Coconut source)
    "runChanLoggingT",  #726 (line in Coconut source)
    "unChanLoggingT",  #727 (line in Coconut source)
    "withChannelLogger",  #728 (line in Coconut source)
    "NoLoggingT",  #729 (line in Coconut source)
    "asNoLoggingT",  #730 (line in Coconut source)
    "noLoggingT",  #731 (line in Coconut source)
    "runNoLoggingT",  #732 (line in Coconut source)
    "mapNoLoggingT",  #733 (line in Coconut source)
    "WriterLoggingT",  #734 (line in Coconut source)
    "asWriterLoggingT",  #735 (line in Coconut source)
    "unWriterLoggingT",  #736 (line in Coconut source)
    "runWriterLoggingT",  #737 (line in Coconut source)
    "execWriterLoggingT",  #738 (line in Coconut source)
    "logDebug",  #739 (line in Coconut source)
    "logWarn",  #740 (line in Coconut source)
    "logError",  #741 (line in Coconut source)
    "logOther",  #742 (line in Coconut source)
    "logDebugSH",  #743 (line in Coconut source)
    "logInfoSH",  #744 (line in Coconut source)
    "logWarnSH",  #745 (line in Coconut source)
    "logErrorSH",  #746 (line in Coconut source)
    "logOtherSH",  #747 (line in Coconut source)
    "logDebugS",  #748 (line in Coconut source)
    "logInfoS",  #749 (line in Coconut source)
    "logWarnS",  #750 (line in Coconut source)
    "logErrorS",  #751 (line in Coconut source)
    "logOtherS",  #752 (line in Coconut source)
    "logWithoutLoc",  #753 (line in Coconut source)
    "logOtherNS",  #754 (line in Coconut source)
    "logOtherN",  #755 (line in Coconut source)
    "logDebugN",  #756 (line in Coconut source)
    "logInfoN",  #757 (line in Coconut source)
    "logWarnN",  #758 (line in Coconut source)
    "logErrorN",  #759 (line in Coconut source)
    "logDebugNS",  #760 (line in Coconut source)
    "logInfoNS",  #761 (line in Coconut source)
    "logWarnNS",  #762 (line in Coconut source)
    "logErrorNS",  #763 (line in Coconut source)
    "logOtherCS",  #764 (line in Coconut source)
    "logDebugCS",  #765 (line in Coconut source)
    "logInfoCS",  #766 (line in Coconut source)
    "logWarnCS",  #767 (line in Coconut source)
    "logErrorCS"]  #768 (line in Coconut source)
