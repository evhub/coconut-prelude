#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3aa5772f

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)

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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

class LevelOther(_coconut_union_LogLevel, _coconut.NamedTuple("LevelOther", [("name", 'str')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('name',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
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
    @_coconut_match_params('0 msg', {"msg": 'T.Any', "return": 'str'})  #98 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def toLogStr', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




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
            raise _coconut_FunctionMatchError('case def _level_name', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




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

    @staticmethod  #166 (line in Coconut source)
    def __monadLoggerLog__(  #167 (line in Coconut source)
        loc: SrcLoc,  #168 (line in Coconut source)
        source: LogSource,  #169 (line in Coconut source)
        level: LogLevel,  #170 (line in Coconut source)
        msg: LogStr, /  #171 (line in Coconut source)
        ) -> T.Any:  #173 (line in Coconut source)
        ...  #167 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #167 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #167 (line in Coconut source)

class MonadLoggerIO(MonadLogger, T.Protocol):  #176 (line in Coconut source)
    """
    class (MonadLogger m, MonadIO m) => MonadLoggerIO m where
        askLoggerIO :: m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
    """  #180 (line in Coconut source)
    @staticmethod  #181 (line in Coconut source)
    def __askLoggerIO__() -> T.Any:  #182 (line in Coconut source)
        ...  #182 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #182 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #182 (line in Coconut source)

if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _log_at(line: LogLine, example: T.Any) -> T.Any:  #185 (line in Coconut source)

        _coconut_case_example_0 = example  #187 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__monadLoggerLog__"):  #189 (line in Coconut source)
            return method(_coconut_case_example_0, "__monadLoggerLog__")(*line)  #190 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #191 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #191 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(  #191 (line in Coconut source)
                monadLoggerLog(*line))  #192 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #194 (line in Coconut source)
        return noInstance("MonadLogger", _coconut_case_example_2)  #194 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 line, example', {"line": 'LogLine', "example": 'T.Any', "return": 'T.Any'})  #185 (line in Coconut source)
    def _log_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_2:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #187 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #187 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_8  #187 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_9  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_2 = True  #187 (line in Coconut source)
            if _coconut_match_check_2:  #187 (line in Coconut source)
                line = _coconut_match_set_name_line  #187 (line in Coconut source)
                example = _coconut_match_set_name_example  #187 (line in Coconut source)
                if (defines)(example, "__monadLoggerLog__"):  #189 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__monadLoggerLog__"))(*line)  #190 (line in Coconut source)
                else:  #189 (line in Coconut source)
                    _coconut_match_check_2 = False  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("line" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("line")  #191 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #191 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_10  #191 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_11  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                line = _coconut_match_set_name_line  #191 (line in Coconut source)
                example = _coconut_match_set_name_example  #191 (line in Coconut source)
                if (defines)(example, "__lift__"):  #191 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #191 (line in Coconut source)
                        monadLoggerLog(*line))  #192 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_2 = False  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #194 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_12  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)
                example = _coconut_match_set_name_example  #194 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLogger", example)  #194 (line in Coconut source)



        if _coconut_match_check_2 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log_at', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def monadLoggerLog(  #197 (line in Coconut source)
    loc: SrcLoc,  #198 (line in Coconut source)
    source: LogSource,  #199 (line in Coconut source)
    level: LogLevel,  #200 (line in Coconut source)
    msg: T.Any  #201 (line in Coconut source)
    ) -> T.Any:  #202 (line in Coconut source)
    """
    monadLoggerLog :: (MonadLogger m, ToLogStr msg) => Loc -> LogSource -> LogLevel -> msg -> m ()
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("monadLoggerLog", _coconut_partial(_log_at, (loc, source, level, toLogStr(msg))))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadLoggerLog)  #197 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def _ask_logger_at(example: T.Any) -> T.Any:  #209 (line in Coconut source)

        _coconut_case_example_3 = example  #211 (line in Coconut source)
        if (defines)(_coconut_case_example_3, "__askLoggerIO__"):  #212 (line in Coconut source)
            return method(_coconut_case_example_3, "__askLoggerIO__")()  #213 (line in Coconut source)
        _coconut_case_example_4 = _coconut_sentinel  #214 (line in Coconut source)
        if (defines)(_coconut_case_example_4, "__lift__"):  #214 (line in Coconut source)
            return method(_coconut_case_example_4, "__lift__")(  #214 (line in Coconut source)
                askLoggerIO)  #215 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #217 (line in Coconut source)
        return noInstance("MonadLoggerIO", _coconut_case_example_5)  #217 (line in Coconut source)


#: askLoggerIO :: MonadLoggerIO m => m (Loc -> LogSource -> LogLevel -> LogStr -> IO ())
#: -- how messages are logged here, for logging from IO (or another thread)
else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #209 (line in Coconut source)
    def _ask_logger_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #209 (line in Coconut source)
        if not _coconut_match_check_3:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #211 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_13  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_match_check_3:  #211 (line in Coconut source)
                example = _coconut_match_set_name_example  #211 (line in Coconut source)
                if (defines)(example, "__askLoggerIO__"):  #212 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__askLoggerIO__"))()  #213 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_3 = False  #211 (line in Coconut source)

        if not _coconut_match_check_3:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #214 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_14  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_match_check_3:  #214 (line in Coconut source)
                example = _coconut_match_set_name_example  #214 (line in Coconut source)
                if (defines)(example, "__lift__"):  #214 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #214 (line in Coconut source)
                        askLoggerIO)  #215 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_3 = False  #214 (line in Coconut source)

        if not _coconut_match_check_3:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #217 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_15  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_3 = True  #217 (line in Coconut source)
            if _coconut_match_check_3:  #217 (line in Coconut source)
                example = _coconut_match_set_name_example  #217 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadLoggerIO", example)  #217 (line in Coconut source)





        if _coconut_match_check_3 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ask_logger_at', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)




askLoggerIO: T.Any = ByType("askLoggerIO", _ask_logger_at)  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)


# LoggingT:


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #228 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #228 (line in Coconut source)
if TYPE_CHECKING:  #228 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.typing.Tuple['ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #228 (line in Coconut source)
        __match_args__ = ('reader',)  #228 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]'):  #228 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #228 (line in Coconut source)
        @_coconut.property  #228 (line in Coconut source)
        def reader(self) -> 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #228 (line in Coconut source)
            raise _coconut.NotImplementedError()  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    class _coconut_data_fields_LoggingT(_coconut.NamedTuple("LoggingT", [("reader", 'ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #228 (line in Coconut source)
        __slots__ = ()  #228 (line in Coconut source)
class LoggingT(_coconut_data_fields_LoggingT[_coconut_typevar_M_0, _coconut_typevar_A_0], TransNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #228 (line in Coconut source)
    """
    newtype LoggingT m a = LoggingT { runLoggingT :: (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a }
    -- a Monad, MonadTrans, MonadIO, MonadUnliftIO, and Alternative; get, ask,
    --  catch, etc. work in it if they do in m (loggingT makes one from a
    --  function)
    """  #234 (line in Coconut source)

    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('reader',)  #228 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #228 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #228 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        reader: ReaderT[T.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)

    @staticmethod  #236 (line in Coconut source)
    @_coconut_tco  #237 (line in Coconut source)
    def __monadLoggerLog__(  #237 (line in Coconut source)
        loc: SrcLoc,  #238 (line in Coconut source)
        source: LogSource,  #239 (line in Coconut source)
        level: LogLevel,  #240 (line in Coconut source)
        msg: LogStr  #241 (line in Coconut source)
        ) -> LoggingT:  #242 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(lambda logger: liftIO(logger(loc, source, level, msg)))  #243 (line in Coconut source)


    @staticmethod  #245 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def __askLoggerIO__() -> LoggingT:  #246 (line in Coconut source)
        return _coconut_tail_call_of(loggingT)(pure)  #246 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #246 (line in Coconut source)

_nullLoggingT: LoggingT = LoggingT.__pure__(None)  #249 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def asLoggingT(m: T.Any) -> LoggingT:  #252 (line in Coconut source)
    """
    asLoggingT :: LoggingT m a -> LoggingT m a
    -- resolves placeholders like pure(x), lift(m), and logInfo(msg) to LoggingT
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullLoggingT)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asLoggingT)  #252 (line in Coconut source)


def loggingT(func: _coconut.typing.Callable[[LogFunc], T.Any]) -> LoggingT:  #260 (line in Coconut source)
    """
    LoggingT :: ((Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a) -> LoggingT m a
    """  #263 (line in Coconut source)
    return LoggingT(ReaderT(func))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(loggingT)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def runLoggingT(m: T.Any, logger: LogFunc) -> T.Any:  #267 (line in Coconut source)
    """
    runLoggingT :: LoggingT m a -> (Loc -> LogSource -> LogLevel -> LogStr -> IO ()) -> m a
    -- logger logs each message
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asLoggingT(m).reader, logger)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runLoggingT)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def mapLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> LoggingT:  #275 (line in Coconut source)
    """
    mapLoggingT :: (m a -> n b) -> LoggingT m a -> LoggingT n b
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: func(runLoggingT(m, logger)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapLoggingT)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def filterLogger(pred: _coconut.typing.Callable[[LogSource, LogLevel], bool], m: T.Any) -> LoggingT:  #282 (line in Coconut source)
    """
    filterLogger :: (LogSource -> LogLevel -> Bool) -> LoggingT m a -> LoggingT m a
    -- only logs the messages whose source and level satisfy pred
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: runLoggingT(  #287 (line in Coconut source)
        m,  #288 (line in Coconut source)
        lambda loc, source, level, msg: when(  #289 (line in Coconut source)
            pred(source, level), logger(loc, source, level, msg))))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterLogger)  #282 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def runStderrLoggingT(m: T.Any) -> T.Any:  #295 (line in Coconut source)
    """
    runStderrLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stderr))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStderrLoggingT)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def runStdoutLoggingT(m: T.Any) -> T.Any:  #302 (line in Coconut source)
    """
    runStdoutLoggingT :: MonadIO m => LoggingT m a -> m a
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, _coconut_partial(defaultOutput, stdout))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStdoutLoggingT)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def runFileLoggingT(path: str, m: T.Any) -> T.Any:  #309 (line in Coconut source)
    """
    runFileLoggingT :: MonadBaseControl IO m => FilePath -> LoggingT m a -> m a
    -- appends to a file
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: bracket(  #314 (line in Coconut source)
        openFile(path, AppendMode()),  #315 (line in Coconut source)
        hClose,  #316 (line in Coconut source)
        lambda h: (seqM)(hSetBuffering(h, LineBuffering()), run(  #317 (line in Coconut source)
            runLoggingT(m, _coconut_partial(defaultOutput, h))))))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runFileLoggingT)  #309 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def runChanLoggingT(chan: Chan[LogLine], m: T.Any) -> T.Any:  #323 (line in Coconut source)
    """
    runChanLoggingT :: MonadIO m => Chan LogLine -> LoggingT m a -> m a
    -- writes the messages to a channel, for unChanLoggingT to log in another
    --  thread
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(runLoggingT)(m, lambda *line: writeChan(chan, line))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runChanLoggingT)  #323 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def unChanLoggingT(chan: Chan[LogLine]) -> T.Any:  #332 (line in Coconut source)
    """
    unChanLoggingT :: (MonadLogger m, MonadIO m) => Chan LogLine -> m void
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(forever)((bind)(liftIO(readChan(chan)), (lambda line: monadLoggerLog(*line))))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unChanLoggingT)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def withChannelLogger(size: int, m: T.Any) -> LoggingT:  #339 (line in Coconut source)
    """
    withChannelLogger :: (MonadBaseControl IO m, MonadIO m) => Int -> LoggingT m a -> LoggingT m a
    -- keeps the last size messages, and only logs them if m throws an
    --  exception
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(loggingT)(lambda logger: (bind)(liftIO(newTBChanIO(size)),  #345 (line in Coconut source)
        (lambda chan:  #346 (line in Coconut source)
        (onException)(  #348 (line in Coconut source)
        runLoggingT(  #346 (line in Coconut source)
            m, lambda *line: _keep_last(chan, logger(*line))),  #347 (line in Coconut source)
        liftIO(_dump(chan))))))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withChannelLogger)  #339 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _keep_last(chan: TBChan[T.Any], action: IO[T.Any]) -> IO[Unit]:  #352 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #353 (line in Coconut source)
        (seqM)(  #355 (line in Coconut source)
        ((bind)(isFullTBChan(chan), (lambda is_full: when(is_full, tryReadTBChan(chan))))),  #354 (line in Coconut source)
        writeTBChan(chan, action)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_last)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _dump(chan: TBChan[IO[T.Any]]) -> IO[Unit]:  #359 (line in Coconut source)
    """Runs the actions that are in chan."""  #360 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(tryReadTBChan(chan)), _coconut_lambda_partial(maybe,  #361 (line in Coconut source)
        IO.__pure__(()), lambda action: (seqM)(action, _dump(chan))))  #362 (line in Coconut source)


# NoLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dump)  #359 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #369 (line in Coconut source)
if TYPE_CHECKING:  #369 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.typing.Tuple['IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #369 (line in Coconut source)
        __match_args__ = ('logging',)  #369 (line in Coconut source)
        def __new__(cls, logging: 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]'):  #369 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #369 (line in Coconut source)
        @_coconut.property  #369 (line in Coconut source)
        def logging(self) -> 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]':  #369 (line in Coconut source)
            raise _coconut.NotImplementedError()  #369 (line in Coconut source)
else:  #369 (line in Coconut source)
    class _coconut_data_fields_NoLoggingT(_coconut.NamedTuple("NoLoggingT", [("logging", 'IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #369 (line in Coconut source)
        __slots__ = ()  #369 (line in Coconut source)
class NoLoggingT(_coconut_data_fields_NoLoggingT[_coconut_typevar_M_1, _coconut_typevar_A_1], TransNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_M_1, _coconut_typevar_A_1]):  #369 (line in Coconut source)
    """
    newtype NoLoggingT m a = NoLoggingT { runNoLoggingT :: m a }
    -- throws messages away
    """  #373 (line in Coconut source)

    __slots__ = ()  #369 (line in Coconut source)
    _coconut_is_data = True  #369 (line in Coconut source)
    __match_args__ = ('logging',)  #369 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #369 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #369 (line in Coconut source)
    def __eq__(self, other):  #369 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #369 (line in Coconut source)
    def __hash__(self):  #369 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #369 (line in Coconut source)
    if not TYPE_CHECKING:  #369 (line in Coconut source)
        logging: IdentityT[_coconut_typevar_M_1, _coconut_typevar_A_1]  #369 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #369 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #369 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #369 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #369 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #369 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (logging,) = _coconut.data_field_getters(1)  #369 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #369 (line in Coconut source)

    @staticmethod  #375 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    def __monadLoggerLog__(  #376 (line in Coconut source)
        loc: SrcLoc,  #377 (line in Coconut source)
        source: LogSource,  #378 (line in Coconut source)
        level: LogLevel,  #379 (line in Coconut source)
        msg: LogStr  #380 (line in Coconut source)
        ) -> NoLoggingT:  #381 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(()))  #382 (line in Coconut source)


    @staticmethod  #384 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def __askLoggerIO__() -> NoLoggingT:  #385 (line in Coconut source)
        return _coconut_tail_call_of(noLoggingT)(pure(_no_logger))  #385 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('logging',))  #385 (line in Coconut source)

_nullNoLoggingT: NoLoggingT = NoLoggingT.__pure__(None)  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _no_logger(  #391 (line in Coconut source)
    loc: SrcLoc,  #392 (line in Coconut source)
    source: LogSource,  #393 (line in Coconut source)
    level: LogLevel,  #394 (line in Coconut source)
    msg: LogStr  #395 (line in Coconut source)
    ) -> IO[Unit]:  #396 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_logger)  #391 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def asNoLoggingT(m: T.Any) -> NoLoggingT:  #399 (line in Coconut source)
    """
    asNoLoggingT :: NoLoggingT m a -> NoLoggingT m a
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullNoLoggingT)  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asNoLoggingT)  #399 (line in Coconut source)


def noLoggingT(m: T.Any) -> NoLoggingT:  #406 (line in Coconut source)
    """
    NoLoggingT :: m a -> NoLoggingT m a
    """  #409 (line in Coconut source)
    return NoLoggingT(IdentityT(m))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noLoggingT)  #406 (line in Coconut source)


def runNoLoggingT(m: T.Any) -> T.Any:  #413 (line in Coconut source)
    """
    runNoLoggingT :: NoLoggingT m a -> m a
    """  #416 (line in Coconut source)
    return asNoLoggingT(m).logging.runIdentityT  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runNoLoggingT)  #413 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def mapNoLoggingT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> NoLoggingT:  #420 (line in Coconut source)
    """
    mapNoLoggingT :: (m a -> n b) -> NoLoggingT m a -> NoLoggingT n b
    """  #423 (line in Coconut source)
    return _coconut_tail_call_of(noLoggingT)(func(runNoLoggingT(m)))  #424 (line in Coconut source)


# WriterLoggingT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapNoLoggingT)  #420 (line in Coconut source)


_coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #430 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #430 (line in Coconut source)
if TYPE_CHECKING:  #430 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.typing.Tuple['WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #430 (line in Coconut source)
        __match_args__ = ('writer',)  #430 (line in Coconut source)
        def __new__(cls, writer: 'WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]'):  #430 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #430 (line in Coconut source)
        @_coconut.property  #430 (line in Coconut source)
        def writer(self) -> 'WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]':  #430 (line in Coconut source)
            raise _coconut.NotImplementedError()  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    class _coconut_data_fields_WriterLoggingT(_coconut.NamedTuple("WriterLoggingT", [("writer", 'WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #430 (line in Coconut source)
        __slots__ = ()  #430 (line in Coconut source)
class WriterLoggingT(_coconut_data_fields_WriterLoggingT[_coconut_typevar_M_2, _coconut_typevar_A_2], TransNewtype[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_M_2, _coconut_typevar_A_2]):  #430 (line in Coconut source)
    """
    newtype WriterLoggingT m a = WriterLoggingT { unWriterLoggingT :: m (a, DList LogLine) }
    -- collects messages, for a program with no IO, or a test
    """  #434 (line in Coconut source)

    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ('writer',)  #430 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        writer: WriterT[T.Any, _coconut_typevar_M_2, _coconut_typevar_A_2]  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (writer,) = _coconut.data_field_getters(1)  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)

    @staticmethod  #436 (line in Coconut source)
    def __monadLoggerLog__(  #437 (line in Coconut source)
        loc: SrcLoc,  #438 (line in Coconut source)
        source: LogSource,  #439 (line in Coconut source)
        level: LogLevel,  #440 (line in Coconut source)
        msg: LogStr  #441 (line in Coconut source)
        ) -> WriterLoggingT:  #442 (line in Coconut source)
        return WriterLoggingT(WriterT.__writer__(((), singleton((loc, source, level, msg)))))  #443 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('writer',))  #443 (line in Coconut source)

_nullWriterLoggingT: WriterLoggingT = WriterLoggingT.__pure__(None)  #446 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #446 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def asWriterLoggingT(m: T.Any) -> WriterLoggingT:  #449 (line in Coconut source)
    """
    asWriterLoggingT :: WriterLoggingT m a -> WriterLoggingT m a
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullWriterLoggingT)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWriterLoggingT)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def unWriterLoggingT(m: T.Any) -> T.Any:  #456 (line in Coconut source)
    """
    unWriterLoggingT :: WriterLoggingT m a -> m (a, DList LogLine)
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(runWriterT)(asWriterLoggingT(m).writer)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unWriterLoggingT)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def runWriterLoggingT(m: T.Any) -> T.Any:  #463 (line in Coconut source)
    """
    runWriterLoggingT :: Functor m => WriterLoggingT m a -> m (a, [LogLine])
    -- the result, and the messages in order
    """  #467 (line in Coconut source)
    if TYPE_CHECKING:  #468 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #468 (line in Coconut source)
    else:  #468 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #468 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
            if TYPE_CHECKING:  #468 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #468 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_sentinel  #468 (line in Coconut source)
                x = _coconut_sentinel  #468 (line in Coconut source)
                lines = _coconut_sentinel  #468 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, lines))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #468 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2)):  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, lines))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_16[0]  #468 (line in Coconut source)
            _coconut_match_set_name_lines = _coconut_match_temp_16[1]  #468 (line in Coconut source)
            if _coconut_match_kwargs:  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, lines))', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            x = _coconut_match_set_name_x  #468 (line in Coconut source)
            lines = _coconut_match_set_name_lines  #468 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #468 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, lines))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #468 (line in Coconut source)
            return (x, _lines(lines))  #468 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((x, _lines(lines))) for [x, lines] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), unWriterLoggingT(m))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterLoggingT)  #463 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _lines(lines: T.Any) -> T.List[LogLine]:  #471 (line in Coconut source)
    if (isinstance)(lines, DList):  #472 (line in Coconut source)
        return _coconut_tail_call_of(toList)(lines)  #472 (line in Coconut source)
    return []  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #471 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def execWriterLoggingT(m: T.Any) -> T.Any:  #476 (line in Coconut source)
    """
    execWriterLoggingT :: Functor m => WriterLoggingT m a -> m [LogLine]
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), runWriterLoggingT(m))  #480 (line in Coconut source)


# Logging, with where it was called from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execWriterLoggingT)  #476 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _caller() -> SrcLoc:  #486 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #486 (line in Coconut source)
        defaultLoc, ident, _called_from("prelude.Control.Monad.Logger"))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caller)  #486 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def logDebug(msg: str) -> T.Any:  #491 (line in Coconut source)
    """
    logDebug :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #494 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), msg)  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebug)  #491 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def logInfo(msg: str) -> T.Any:  #498 (line in Coconut source)
    """
    logInfo :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), msg)  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfo)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def logWarn(msg: str) -> T.Any:  #505 (line in Coconut source)
    """
    logWarn :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), msg)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarn)  #505 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def logError(msg: str) -> T.Any:  #512 (line in Coconut source)
    """
    logError :: (HasCallStack, MonadLogger m) => Text -> m ()
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), msg)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logError)  #512 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def logOther(level: str, msg: str) -> T.Any:  #519 (line in Coconut source)
    """
    logOther :: (HasCallStack, MonadLogger m) => Text -> Text -> m ()
    -- with the name of a level of your own
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), msg)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOther)  #519 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def logDebugSH(x: T.Any) -> T.Any:  #527 (line in Coconut source)
    """
    logDebugSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelDebug(), show(x))  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugSH)  #527 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def logInfoSH(x: T.Any) -> T.Any:  #534 (line in Coconut source)
    """
    logInfoSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelInfo(), show(x))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoSH)  #534 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def logWarnSH(x: T.Any) -> T.Any:  #541 (line in Coconut source)
    """
    logWarnSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelWarn(), show(x))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnSH)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def logErrorSH(x: T.Any) -> T.Any:  #548 (line in Coconut source)
    """
    logErrorSH :: (HasCallStack, MonadLogger m, Show a) => a -> m ()
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelError(), show(x))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorSH)  #548 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def logOtherSH(level: str, x: T.Any) -> T.Any:  #555 (line in Coconut source)
    """
    logOtherSH :: (HasCallStack, MonadLogger m, Show a) => Text -> a -> m ()
    """  #558 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), "", LevelOther(level), show(x))  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherSH)  #555 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def logDebugS(source: LogSource, msg: str) -> T.Any:  #562 (line in Coconut source)
    """
    logDebugS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelDebug(), msg)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugS)  #562 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def logInfoS(source: LogSource, msg: str) -> T.Any:  #569 (line in Coconut source)
    """
    logInfoS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelInfo(), msg)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoS)  #569 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def logWarnS(source: LogSource, msg: str) -> T.Any:  #576 (line in Coconut source)
    """
    logWarnS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #579 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelWarn(), msg)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnS)  #576 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def logErrorS(source: LogSource, msg: str) -> T.Any:  #583 (line in Coconut source)
    """
    logErrorS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> m ()
    """  #586 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelError(), msg)  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorS)  #583 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def logOtherS(source: LogSource, level: str, msg: str) -> T.Any:  #590 (line in Coconut source)
    """
    logOtherS :: (HasCallStack, MonadLogger m) => LogSource -> Text -> Text -> m ()
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_caller(), source, LevelOther(level), msg)  #594 (line in Coconut source)


# Without:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherS)  #590 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def logWithoutLoc(source: LogSource, level: LogLevel, msg: T.Any) -> T.Any:  #600 (line in Coconut source)
    """
    logWithoutLoc :: (MonadLogger m, ToLogStr msg) => LogSource -> LogLevel -> msg -> m ()
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(defaultLoc, source, level, msg)  #604 (line in Coconut source)


#: logOtherNS :: MonadLogger m => LogSource -> LogLevel -> Text -> m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWithoutLoc)  #600 (line in Coconut source)


logOtherNS = logWithoutLoc  #608 (line in Coconut source)
#: logOtherN :: MonadLogger m => LogLevel -> Text -> m ()
logOtherN = _coconut_partial(logWithoutLoc, "")  #610 (line in Coconut source)

#: logDebugN :: MonadLogger m => Text -> m ()
logDebugN = _coconut_partial(logOtherN, LevelDebug())  #613 (line in Coconut source)

#: logInfoN :: MonadLogger m => Text -> m ()
logInfoN = _coconut_partial(logOtherN, LevelInfo())  #616 (line in Coconut source)

#: logWarnN :: MonadLogger m => Text -> m ()
logWarnN = _coconut_partial(logOtherN, LevelWarn())  #619 (line in Coconut source)

#: logErrorN :: MonadLogger m => Text -> m ()
logErrorN = _coconut_partial(logOtherN, LevelError())  #622 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def logDebugNS(source: LogSource, msg: str) -> T.Any:  #625 (line in Coconut source)
    """
    logDebugNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelDebug(), msg)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugNS)  #625 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def logInfoNS(source: LogSource, msg: str) -> T.Any:  #632 (line in Coconut source)
    """
    logInfoNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelInfo(), msg)  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoNS)  #632 (line in Coconut source)


@_coconut_tco  #639 (line in Coconut source)
def logWarnNS(source: LogSource, msg: str) -> T.Any:  #639 (line in Coconut source)
    """
    logWarnNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #642 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelWarn(), msg)  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnNS)  #639 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def logErrorNS(source: LogSource, msg: str) -> T.Any:  #646 (line in Coconut source)
    """
    logErrorNS :: MonadLogger m => LogSource -> Text -> m ()
    """  #649 (line in Coconut source)
    return _coconut_tail_call_of(logWithoutLoc)(source, LevelError(), msg)  #650 (line in Coconut source)


# With where a CallStack says:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorNS)  #646 (line in Coconut source)


def _stack_location(stack: CallStack) -> SrcLoc:  #656 (line in Coconut source)
    return next(  #656 (line in Coconut source)
        (loc for _, loc in stack.calls), defaultLoc)  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stack_location)  #656 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def logOtherCS(stack: CallStack, level: LogLevel, msg: str) -> T.Any:  #661 (line in Coconut source)
    """
    logOtherCS :: MonadLogger m => CallStack -> LogLevel -> Text -> m ()
    """  #664 (line in Coconut source)
    return _coconut_tail_call_of(monadLoggerLog)(_stack_location(stack), "", level, msg)  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logOtherCS)  #661 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def logDebugCS(stack: CallStack, msg: str) -> T.Any:  #668 (line in Coconut source)
    """
    logDebugCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #671 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelDebug(), msg)  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logDebugCS)  #668 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def logInfoCS(stack: CallStack, msg: str) -> T.Any:  #675 (line in Coconut source)
    """
    logInfoCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelInfo(), msg)  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logInfoCS)  #675 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def logWarnCS(stack: CallStack, msg: str) -> T.Any:  #682 (line in Coconut source)
    """
    logWarnCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelWarn(), msg)  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logWarnCS)  #682 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def logErrorCS(stack: CallStack, msg: str) -> T.Any:  #689 (line in Coconut source)
    """
    logErrorCS :: MonadLogger m => CallStack -> Text -> m ()
    """  #692 (line in Coconut source)
    return _coconut_tail_call_of(logOtherCS)(stack, LevelError(), msg)  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logErrorCS)  #689 (line in Coconut source)


__all__ = [  #696 (line in Coconut source)
    "LevelDebug",  #697 (line in Coconut source)
    "LevelInfo",  #698 (line in Coconut source)
    "LevelWarn",  #699 (line in Coconut source)
    "LevelError",  #700 (line in Coconut source)
    "LevelOther",  #701 (line in Coconut source)
    "LogSource",  #702 (line in Coconut source)
    "LogStr",  #703 (line in Coconut source)
    "LogLine",  #704 (line in Coconut source)
    "LogFunc",  #705 (line in Coconut source)
    "logInfo",  #706 (line in Coconut source)
    "LogLevel",  #707 (line in Coconut source)
    "Loc",  #708 (line in Coconut source)
    "defaultLoc",  #709 (line in Coconut source)
    "toLogStr",  #710 (line in Coconut source)
    "fromLogStr",  #711 (line in Coconut source)
    "defaultLogStr",  #712 (line in Coconut source)
    "defaultOutput",  #713 (line in Coconut source)
    "MonadLogger",  #714 (line in Coconut source)
    "MonadLoggerIO",  #715 (line in Coconut source)
    "monadLoggerLog",  #716 (line in Coconut source)
    "askLoggerIO",  #717 (line in Coconut source)
    "LoggingT",  #718 (line in Coconut source)
    "asLoggingT",  #719 (line in Coconut source)
    "loggingT",  #720 (line in Coconut source)
    "runLoggingT",  #721 (line in Coconut source)
    "mapLoggingT",  #722 (line in Coconut source)
    "filterLogger",  #723 (line in Coconut source)
    "runStderrLoggingT",  #724 (line in Coconut source)
    "runStdoutLoggingT",  #725 (line in Coconut source)
    "runFileLoggingT",  #726 (line in Coconut source)
    "runChanLoggingT",  #727 (line in Coconut source)
    "unChanLoggingT",  #728 (line in Coconut source)
    "withChannelLogger",  #729 (line in Coconut source)
    "NoLoggingT",  #730 (line in Coconut source)
    "asNoLoggingT",  #731 (line in Coconut source)
    "noLoggingT",  #732 (line in Coconut source)
    "runNoLoggingT",  #733 (line in Coconut source)
    "mapNoLoggingT",  #734 (line in Coconut source)
    "WriterLoggingT",  #735 (line in Coconut source)
    "asWriterLoggingT",  #736 (line in Coconut source)
    "unWriterLoggingT",  #737 (line in Coconut source)
    "runWriterLoggingT",  #738 (line in Coconut source)
    "execWriterLoggingT",  #739 (line in Coconut source)
    "logDebug",  #740 (line in Coconut source)
    "logWarn",  #741 (line in Coconut source)
    "logError",  #742 (line in Coconut source)
    "logOther",  #743 (line in Coconut source)
    "logDebugSH",  #744 (line in Coconut source)
    "logInfoSH",  #745 (line in Coconut source)
    "logWarnSH",  #746 (line in Coconut source)
    "logErrorSH",  #747 (line in Coconut source)
    "logOtherSH",  #748 (line in Coconut source)
    "logDebugS",  #749 (line in Coconut source)
    "logInfoS",  #750 (line in Coconut source)
    "logWarnS",  #751 (line in Coconut source)
    "logErrorS",  #752 (line in Coconut source)
    "logOtherS",  #753 (line in Coconut source)
    "logWithoutLoc",  #754 (line in Coconut source)
    "logOtherNS",  #755 (line in Coconut source)
    "logOtherN",  #756 (line in Coconut source)
    "logDebugN",  #757 (line in Coconut source)
    "logInfoN",  #758 (line in Coconut source)
    "logWarnN",  #759 (line in Coconut source)
    "logErrorN",  #760 (line in Coconut source)
    "logDebugNS",  #761 (line in Coconut source)
    "logInfoNS",  #762 (line in Coconut source)
    "logWarnNS",  #763 (line in Coconut source)
    "logErrorNS",  #764 (line in Coconut source)
    "logOtherCS",  #765 (line in Coconut source)
    "logDebugCS",  #766 (line in Coconut source)
    "logInfoCS",  #767 (line in Coconut source)
    "logWarnCS",  #768 (line in Coconut source)
    "logErrorCS"]  #769 (line in Coconut source)
