#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xccdba374

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Test/Hspec/Core/Formatters.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Core.Formatters: how results are shown.

checks (the default) shows a tree of examples with a mark after each, specdoc
the same with "FAILED" instead of marks, progress a dot for each, failed_examples
only what failed, and silent nothing. A new one is a changed copy of one of
those, whose fields are actions in FormatM:

    counts = silent._replace(formatterDone=getFailCount `bind` (n => writeLine(str(n))))
    hspecWith(defaultConfig._replace(configFormatter=Just(counts)), spec)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
import re as _re  #14 (line in Coconut source)
import time as _time  #15 (line in Coconut source)

from prelude.base.classes import Monadic  #17 (line in Coconut source)
from prelude.base.classes import asTypeOf  #17 (line in Coconut source)
from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.classes import seqM  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.foldable import mapM_  #19 (line in Coconut source)
from prelude.base.io import IO  #20 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.Data.Algorithm.Diff import First  #22 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Second  #22 (line in Coconut source)
from prelude.Data.Algorithm.Diff import Both  #22 (line in Coconut source)
from prelude.Data.Algorithm.Diff import getGroupedDiff  #22 (line in Coconut source)
from prelude.Data.IORef import IORef  #23 (line in Coconut source)
from prelude.Data.IORef import readIORef  #23 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #24 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import FailureReason  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import NoReason  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Reason  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import ExpectedButGot  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Error  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Success  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Pending  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Failure  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import formatException  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import _plural  #25 (line in Coconut source)


#: type Path = ([String], String)
#: -- the groups that something is in, and its description
if TYPE_CHECKING:  #41 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", '(_coconut.typing.Tuple[T.Tuple[str, ...], str])')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    Path = _coconut_type_alias('Path', '(_coconut.typing.Tuple[T.Tuple[str, ...], str])', _coconut.globals())  #41 (line in Coconut source)



class Item(_coconut.typing.NamedTuple("Item", [("itemLocation", 'Maybe[SrcLoc]'), ("itemDuration", 'float'), ("itemInfo", 'str'), ("itemResult", 'T.Any')])):  #44 (line in Coconut source)
    """
    data Item = Item {itemLocation :: Maybe Location, itemDuration :: Seconds, itemInfo :: String, itemResult :: Result}
    -- an example that has run
    """  #53 (line in Coconut source)


    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('itemLocation', 'itemDuration', 'itemInfo', 'itemResult')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        itemLocation: Maybe[SrcLoc]  #44 (line in Coconut source)
        itemDuration: float  #44 (line in Coconut source)
        itemInfo: str  #44 (line in Coconut source)
        itemResult: T.Any  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemLocation, itemDuration, itemInfo, itemResult,) = _coconut.data_field_getters(4)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemLocation', 'itemDuration', 'itemInfo', 'itemResult'))  #44 (line in Coconut source)

class FailureRecord(_coconut.typing.NamedTuple("FailureRecord", [("failureRecordLocation", 'Maybe[SrcLoc]'), ("failureRecordPath", 'Path'), ("failureRecordMessage", 'FailureReason')])):  #56 (line in Coconut source)
    """
    data FailureRecord = FailureRecord {failureRecordLocation :: Maybe Location, failureRecordPath :: Path, failureRecordMessage :: FailureReason}
    """  #63 (line in Coconut source)


    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('failureRecordLocation', 'failureRecordPath', 'failureRecordMessage')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        failureRecordLocation: Maybe[SrcLoc]  #56 (line in Coconut source)
        failureRecordPath: Path  #56 (line in Coconut source)
        failureRecordMessage: FailureReason  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (failureRecordLocation, failureRecordPath, failureRecordMessage,) = _coconut.data_field_getters(3)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('failureRecordLocation', 'failureRecordPath', 'failureRecordMessage'))  #56 (line in Coconut source)

class FormatConfig(_coconut.typing.NamedTuple("FormatConfig", [("write", '_coconut.typing.Callable[[str], T.Any]'), ("results", 'IORef[T.Tuple[(_coconut.typing.Tuple[Path, Item]), ...]]'), ("startTime", 'float'), ("startCPUTime", 'float'), ("useColor", 'bool'), ("reportProgress", 'bool'), ("outputUnicode", 'bool'), ("useDiff", 'bool'), ("diffContext", 'Maybe[int]'), ("printTimes", 'bool'), ("printCpuTime", 'bool'), ("usedSeed", 'int'), ("expectedTotalCount", 'int'), ("expertMode", 'bool')])):  #66 (line in Coconut source)
    """
    data FormatConfig
    -- what a formatter can find out, and where it writes
    """  #85 (line in Coconut source)


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('write', 'results', 'startTime', 'startCPUTime', 'useColor', 'reportProgress', 'outputUnicode', 'useDiff', 'diffContext', 'printTimes', 'printCpuTime', 'usedSeed', 'expectedTotalCount', 'expertMode')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        write: _coconut.typing.Callable[[str], T.Any]  #66 (line in Coconut source)
        results: IORef[T.Tuple[(_coconut.typing.Tuple[Path, Item]), ...]]  #66 (line in Coconut source)
        startTime: float  #66 (line in Coconut source)
        startCPUTime: float  #66 (line in Coconut source)
        useColor: bool  #66 (line in Coconut source)
        reportProgress: bool  #66 (line in Coconut source)
        outputUnicode: bool  #66 (line in Coconut source)
        useDiff: bool  #66 (line in Coconut source)
        diffContext: Maybe[int]  #66 (line in Coconut source)
        printTimes: bool  #66 (line in Coconut source)
        printCpuTime: bool  #66 (line in Coconut source)
        usedSeed: int  #66 (line in Coconut source)
        expectedTotalCount: int  #66 (line in Coconut source)
        expertMode: bool  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (write, results, startTime, startCPUTime, useColor, reportProgress, outputUnicode, useDiff, diffContext, printTimes, printCpuTime, usedSeed, expectedTotalCount, expertMode,) = _coconut.data_field_getters(14)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    def __new__(cls,  #66 (line in Coconut source)
        write: _coconut.typing.Callable[[str], T.Any],  #67 (line in Coconut source)
        results: IORef[T.Tuple[(_coconut.typing.Tuple[Path, Item]), ...]],  #68 (line in Coconut source)
        startTime: float,  #69 (line in Coconut source)
        startCPUTime: float,  #70 (line in Coconut source)
        useColor: bool=False,  #71 (line in Coconut source)
        reportProgress: bool=False,  #72 (line in Coconut source)
        outputUnicode: bool=True,  #73 (line in Coconut source)
        useDiff: bool=True,  #74 (line in Coconut source)
        diffContext: Maybe[int]=Just(3),  #75 (line in Coconut source)
        printTimes: bool=False,  #76 (line in Coconut source)
        printCpuTime: bool=False,  #77 (line in Coconut source)
        usedSeed: int=0,  #78 (line in Coconut source)
        expectedTotalCount: int=0,  #79 (line in Coconut source)
        expertMode: bool=False):  #80 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (write, results, startTime, startCPUTime, useColor, reportProgress, outputUnicode, useDiff, diffContext, printTimes, printCpuTime, usedSeed, expectedTotalCount, expertMode))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1], 6: __new__.__defaults__[2], 7: __new__.__defaults__[3], 8: __new__.__defaults__[4], 9: __new__.__defaults__[5], 10: __new__.__defaults__[6], 11: __new__.__defaults__[7], 12: __new__.__defaults__[8], 13: __new__.__defaults__[9]}  #66 (line in Coconut source)
        _field_defaults = {"useColor": __new__.__defaults__[0], "reportProgress": __new__.__defaults__[1], "outputUnicode": __new__.__defaults__[2], "useDiff": __new__.__defaults__[3], "diffContext": __new__.__defaults__[4], "printTimes": __new__.__defaults__[5], "printCpuTime": __new__.__defaults__[6], "usedSeed": __new__.__defaults__[7], "expectedTotalCount": __new__.__defaults__[8], "expertMode": __new__.__defaults__[9]}  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('write', 'results', 'startTime', 'startCPUTime', 'useColor', 'reportProgress', 'outputUnicode', 'useDiff', 'diffContext', 'printTimes', 'printCpuTime', 'usedSeed', 'expectedTotalCount', 'expertMode'))  #66 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #88 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #100 (line in Coconut source)
if TYPE_CHECKING:  #88 (line in Coconut source)
    class _coconut_data_fields_FormatM(_coconut.typing.Tuple['_coconut.typing.Callable[[FormatConfig], IO[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #88 (line in Coconut source)
        __match_args__ = ('runFormatM',)  #88 (line in Coconut source)
        def __new__(cls, runFormatM: '_coconut.typing.Callable[[FormatConfig], IO[_coconut_typevar_A_0]]'):  #88 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #88 (line in Coconut source)
        @_coconut.property  #88 (line in Coconut source)
        def runFormatM(self) -> '_coconut.typing.Callable[[FormatConfig], IO[_coconut_typevar_A_0]]':  #88 (line in Coconut source)
            raise _coconut.NotImplementedError()  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    class _coconut_data_fields_FormatM(_coconut.typing.NamedTuple("FormatM", [("runFormatM", '_coconut.typing.Callable[[FormatConfig], IO[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #88 (line in Coconut source)
        __slots__ = ()  #88 (line in Coconut source)
class FormatM(_coconut_data_fields_FormatM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #88 (line in Coconut source)
    """
    newtype FormatM a
    -- what a formatter does: IO that can read the FormatConfig
    """  #92 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('runFormatM',)  #88 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        runFormatM: _coconut.typing.Callable[[FormatConfig], IO[_coconut_typevar_A_0]]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runFormatM,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

    @staticmethod  #93 (line in Coconut source)
    def __pure__(x: T.Any) -> FormatM[T.Any]:  #94 (line in Coconut source)
        return FormatM(lambda _: IO.__pure__(x))  #94 (line in Coconut source)


    def __fmap__(  #96 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> FormatM[_coconut_typevar_B_0]:  #97 (line in Coconut source)
        return FormatM(  #96 (line in Coconut source)
            _coconut_base_compose(self.runFormatM, (_coconut_partial(fmap, func), 0, False)))  #97 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], FormatM[_coconut_typevar_B_1]]) -> FormatM[_coconut_typevar_B_1]:  #100 (line in Coconut source)
        return FormatM(  #101 (line in Coconut source)
            lambda config: (bind)(self.runFormatM(config),  #102 (line in Coconut source)
                (lambda x: ((asTypeOf)(func(x), _none)).runFormatM(config))))  #103 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> FormatM[T.Any]:  #108 (line in Coconut source)
        return FormatM(lambda _: io)  #108 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runFormatM',))  #108 (line in Coconut source)

_none: FormatM[T.Any] = FormatM.__pure__(())  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #114 (line in Coconut source)

def getConfigValue(func: _coconut.typing.Callable[[FormatConfig], _coconut_typevar_A_1]) -> FormatM[_coconut_typevar_A_1]:  #114 (line in Coconut source)
    """
    getConfigValue :: (FormatConfig -> a) -> FormatM a
    """  #117 (line in Coconut source)
    return FormatM(lambda config: IO.__pure__(func(config)))  #118 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getConfigValue)  #114 (line in Coconut source)


def write(text: str) -> FormatM[Unit]:  #124 (line in Coconut source)
    """
    write :: String -> FormatM ()
    """  #127 (line in Coconut source)
    return FormatM(lambda config: (fmap)(const(()), IO(lambda: config.write(text))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def writeLine(text: str) -> FormatM[Unit]:  #131 (line in Coconut source)
    """
    writeLine :: String -> FormatM ()
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(write)(text + "\n")  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeLine)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def writeTransient(text: str) -> FormatM[Unit]:  #138 (line in Coconut source)
    """
    writeTransient :: String -> FormatM ()
    -- writes something that the next write replaces, if that's possible
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getConfigValue(((lambda _coconut_obj: _coconut_obj.reportProgress) if TYPE_CHECKING else _coconut.operator.attrgetter("reportProgress"))),  #143 (line in Coconut source)
        (lambda possible: write(f"\r\x1b[K{text}\r") if possible else _none))  #144 (line in Coconut source)


#: the escape codes of the colors
if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTransient)  #138 (line in Coconut source)


_red, _green, _yellow, _cyan = (f"\x1b[{n}m" for n in (31, 32, 33, 36))  #149 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #152 (line in Coconut source)

def _with_color(color: str, action: FormatM[_coconut_typevar_A_2]) -> FormatM[_coconut_typevar_A_2]:  #152 (line in Coconut source)
    return FormatM(  #153 (line in Coconut source)
        lambda config: (_between(color, action) if config.useColor else action).runFormatM(  #154 (line in Coconut source)
            config))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_color)  #152 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #160 (line in Coconut source)

@do  #160 (line in Coconut source)
async def _between(color: str, action: FormatM[_coconut_typevar_A_3]) -> FormatM[_coconut_typevar_A_3]:  #161 (line in Coconut source)
    await write(color)  #162 (line in Coconut source)
    result = await action  #163 (line in Coconut source)
    await write("\x1b[0m")  #164 (line in Coconut source)
    return pure(result)  #165 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #160 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def withInfoColor(action: FormatM[_coconut_typevar_A_4]) -> FormatM[_coconut_typevar_A_4]:  #168 (line in Coconut source)
    """
    withInfoColor :: FormatM a -> FormatM a
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_with_color)(_cyan, action)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withInfoColor)  #168 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def withSuccessColor(action: FormatM[_coconut_typevar_A_5]) -> FormatM[_coconut_typevar_A_5]:  #175 (line in Coconut source)
    """
    withSuccessColor :: FormatM a -> FormatM a
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(_with_color)(_green, action)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSuccessColor)  #175 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def withPendingColor(action: FormatM[_coconut_typevar_A_6]) -> FormatM[_coconut_typevar_A_6]:  #182 (line in Coconut source)
    """
    withPendingColor :: FormatM a -> FormatM a
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_with_color)(_yellow, action)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPendingColor)  #182 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def withFailColor(action: FormatM[_coconut_typevar_A_7]) -> FormatM[_coconut_typevar_A_7]:  #189 (line in Coconut source)
    """
    withFailColor :: FormatM a -> FormatM a
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(_with_color)(_red, action)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFailColor)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def extraChunk(text: str) -> FormatM[Unit]:  #196 (line in Coconut source)
    """
    extraChunk :: String -> FormatM ()
    -- writes a part of what's expected that wasn't there
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_with_color)(_green, write(text))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extraChunk)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def missingChunk(text: str) -> FormatM[Unit]:  #204 (line in Coconut source)
    """
    missingChunk :: String -> FormatM ()
    -- writes a part of what there was that isn't expected
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_with_color)(_red, write(text))  #209 (line in Coconut source)


# Counting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(missingChunk)  #204 (line in Coconut source)


def _results() -> FormatM[T.Tuple[(_coconut.typing.Tuple[Path, Item]), ...]]:  #215 (line in Coconut source)
    return FormatM(lambda config: readIORef(config.results))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results)  #215 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def _count(status: type) -> FormatM[int]:  #219 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #220 (line in Coconut source)
        lambda results: len(  #221 (line in Coconut source)
            [item for _, item in results if (isinstance)(item.itemResult, status)]),  #222 (line in Coconut source)
        _results())  #220 (line in Coconut source)


#: getSuccessCount :: FormatM Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_count)  #219 (line in Coconut source)


getSuccessCount = _count(Success)  #228 (line in Coconut source)

#: getPendingCount :: FormatM Int
getPendingCount = _count(Pending)  #231 (line in Coconut source)

#: getFailCount :: FormatM Int
getFailCount = _count(Failure)  #234 (line in Coconut source)

#: getTotalCount :: FormatM Int
getTotalCount = (fmap)(len, _results())  #237 (line in Coconut source)

#: getExpectedTotalCount :: FormatM Int
getExpectedTotalCount = getConfigValue(((lambda _coconut_obj: _coconut_obj.expectedTotalCount) if TYPE_CHECKING else _coconut.operator.attrgetter("expectedTotalCount")))  #240 (line in Coconut source)

#: getRealTime :: FormatM Seconds
getRealTime: FormatM[float] = FormatM(  #243 (line in Coconut source)
    lambda config: IO(lambda: _time.monotonic() - config.startTime))  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)

#: getCPUTime :: FormatM (Maybe Seconds)
#: -- Nothing() unless it's to be shown
getCPUTime: FormatM[Maybe[float]] = FormatM(lambda config: IO(  #249 (line in Coconut source)
    lambda: Just(  #250 (line in Coconut source)
        _time.process_time() - config.startCPUTime  #251 (line in Coconut source)
    ) if config.printCpuTime else Nothing()))  #252 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #249 (line in Coconut source)

#: getFailMessages :: FormatM [FailureRecord]
getFailMessages: FormatM[T.List[FailureRecord]] = (fmap)(lambda results: [  #256 (line in Coconut source)
    FailureRecord(item.itemResult.location, path, item.itemResult.reason)  #257 (line in Coconut source)
    for path, item in results if (isinstance)(item.itemResult, Failure)],  #258 (line in Coconut source)
    _results())  #256 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #256 (line in Coconut source)


# Formatters:


class Formatter(_coconut.typing.NamedTuple("Formatter", [("formatterStarted", 'FormatM[T.Any]'), ("formatterGroupStarted", '_coconut.typing.Callable[[Path], FormatM[T.Any]]'), ("formatterGroupDone", '_coconut.typing.Callable[[Path], FormatM[T.Any]]'), ("formatterItemStarted", '_coconut.typing.Callable[[Path], FormatM[T.Any]]'), ("formatterItemDone", '_coconut.typing.Callable[[Path, Item], FormatM[T.Any]]'), ("formatterDone", 'FormatM[T.Any]')])):  #265 (line in Coconut source)
    """
    data Formatter = Formatter {formatterStarted, formatterGroupStarted, ... :: ... FormatM ()}
    -- what to do when something happens; formatterItemDone runs once an
    --  example is among the results that getFailCount and such count
    """  #277 (line in Coconut source)


#: silent :: Formatter
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('formatterStarted', 'formatterGroupStarted', 'formatterGroupDone', 'formatterItemStarted', 'formatterItemDone', 'formatterDone')  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        formatterStarted: FormatM[T.Any]  #265 (line in Coconut source)
        formatterGroupStarted: _coconut.typing.Callable[[Path], FormatM[T.Any]]  #265 (line in Coconut source)
        formatterGroupDone: _coconut.typing.Callable[[Path], FormatM[T.Any]]  #265 (line in Coconut source)
        formatterItemStarted: _coconut.typing.Callable[[Path], FormatM[T.Any]]  #265 (line in Coconut source)
        formatterItemDone: _coconut.typing.Callable[[Path, Item], FormatM[T.Any]]  #265 (line in Coconut source)
        formatterDone: FormatM[T.Any]  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (formatterStarted, formatterGroupStarted, formatterGroupDone, formatterItemStarted, formatterItemDone, formatterDone,) = _coconut.data_field_getters(6)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)
    def __new__(cls,  #265 (line in Coconut source)
        formatterStarted: FormatM[T.Any]=_none,  #266 (line in Coconut source)
        formatterGroupStarted: _coconut.typing.Callable[[Path], FormatM[T.Any]]=const(_none),  #267 (line in Coconut source)
        formatterGroupDone: _coconut.typing.Callable[[Path], FormatM[T.Any]]=const(_none),  #268 (line in Coconut source)
        formatterItemStarted: _coconut.typing.Callable[[Path], FormatM[T.Any]]=const(_none),  #269 (line in Coconut source)
        formatterItemDone: _coconut.typing.Callable[[Path, Item], FormatM[T.Any]]=const(_none),  #270 (line in Coconut source)
        formatterDone: FormatM[T.Any]=_none):  #271 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (formatterStarted, formatterGroupStarted, formatterGroupDone, formatterItemStarted, formatterItemDone, formatterDone))  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #265 (line in Coconut source)
        _field_defaults = {"formatterStarted": __new__.__defaults__[0], "formatterGroupStarted": __new__.__defaults__[1], "formatterGroupDone": __new__.__defaults__[2], "formatterItemStarted": __new__.__defaults__[3], "formatterItemDone": __new__.__defaults__[4], "formatterDone": __new__.__defaults__[5]}  #265 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('formatterStarted', 'formatterGroupStarted', 'formatterGroupDone', 'formatterItemStarted', 'formatterItemDone', 'formatterDone'))  #265 (line in Coconut source)

silent = Formatter()  #281 (line in Coconut source)


def _indentation(path: Path) -> str:  #284 (line in Coconut source)
    return "  " * len(path[0])  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indentation)  #284 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _indent_by(indentation: str, message: str) -> FormatM[T.Any]:  #287 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(mapM_(lambda line: writeLine(indentation + line), message.splitlines()), _none)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent_by)  #287 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _times(duration: float) -> FormatM[str]:  #291 (line in Coconut source)
    _coconut_where_ms_0 = int(duration * 1000)  #293 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda wanted: f" ({_coconut_where_ms_0}ms)" if wanted and _coconut_where_ms_0 else "", getConfigValue(((lambda _coconut_obj: _coconut_obj.printTimes) if TYPE_CHECKING else _coconut.operator.attrgetter("printTimes"))))  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #291 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _reason_pending(indentation: str, result: T.Any) -> FormatM[T.Any]:  #296 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #298 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        if _coconut.isinstance(result, Pending) and _coconut.bool():  #298 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Pending)(result)[1]  #298 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #298 (line in Coconut source)
            reason = _coconut.fields_of(Just)(_coconut_case_item_0)[0]  #298 (line in Coconut source)
            return _indent_by(  #298 (line in Coconut source)
                indentation, "# PENDING: " + reason)  #299 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #301 (line in Coconut source)
        if _coconut.isinstance(result, Pending) and _coconut.bool():  #301 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Pending)(result)[1]  #301 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #301 (line in Coconut source)
            return _indent_by(  #301 (line in Coconut source)
                indentation, "# PENDING: No reason given")  #302 (line in Coconut source)
        return _none  #304 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('2 indentation, result', {"indentation": 'str', "result": 'T.Any', "return": 'FormatM[T.Any]'})  #297 (line in Coconut source)
    def _reason_pending(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_0:  #298 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("indentation" not in _coconut_match_kwargs):  #298 (line in Coconut source)
                _coconut_match_set_name_indentation = _coconut_match_args[0]  #298 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Pending):  #298 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #298 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[1]  #298 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Just):  #298 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #298 (line in Coconut source)
                                _coconut_match_set_name_reason = _coconut_match_temp_3[0]  #298 (line in Coconut source)
                                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                                    _coconut_match_check_0 = True  #298 (line in Coconut source)
            if _coconut_match_check_0:  #298 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #298 (line in Coconut source)
                reason = _coconut_match_set_name_reason  #298 (line in Coconut source)

                return _coconut_tail_call_of(_indent_by)(  #298 (line in Coconut source)
                    indentation, "# PENDING: " + reason)  #299 (line in Coconut source)

        if not _coconut_match_check_0:  #301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("indentation" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                _coconut_match_set_name_indentation = _coconut_match_args[0]  #301 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Pending):  #301 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #301 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[1]  #301 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Nothing):  #301 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #301 (line in Coconut source)
                                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                    _coconut_match_check_0 = True  #301 (line in Coconut source)
            if _coconut_match_check_0:  #301 (line in Coconut source)
                indentation = _coconut_match_set_name_indentation  #301 (line in Coconut source)

                return _coconut_tail_call_of(_indent_by)(  #301 (line in Coconut source)
                    indentation, "# PENDING: No reason given")  #302 (line in Coconut source)

        if not _coconut_match_check_0:  #304 (line in Coconut source)
            if _coconut_match_args_len == 2:  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_0 = True  #304 (line in Coconut source)
            if _coconut_match_check_0:  #304 (line in Coconut source)

                return _none  #304 (line in Coconut source)



        if _coconut_match_check_0 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reason_pending:', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




if TYPE_CHECKING:  #307 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #307 (line in Coconut source)
    def _color_of(result: T.Any) -> (_coconut.typing.Callable[[FormatM[_coconut_typevar_A_8]], FormatM[_coconut_typevar_A_8]]):  #307 (line in Coconut source)
        """The function that colors text by a result."""  #307 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Success, 'Success', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Success, _coconut.typing.cast(Success, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_1):  #310 (line in Coconut source)
            return withSuccessColor  #310 (line in Coconut source)
        if _coconut.isinstance(result, Pending):  #311 (line in Coconut source)
            return withPendingColor  #311 (line in Coconut source)
        return withFailColor  #312 (line in Coconut source)


else:  #307 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'T.Any'})  #307 (line in Coconut source)
    def _color_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)
        """The function that colors text by a result."""  #307 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        if not _coconut_match_check_1:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Success):  #310 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Success, 'Success', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_1 = True  #310 (line in Coconut source)
            if _coconut_match_check_1:  #310 (line in Coconut source)

                return withSuccessColor  #310 (line in Coconut source)

        if not _coconut_match_check_1:  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Pending):  #311 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_1 = True  #311 (line in Coconut source)
            if _coconut_match_check_1:  #311 (line in Coconut source)

                return withPendingColor  #311 (line in Coconut source)

        if not _coconut_match_check_1:  #312 (line in Coconut source)
            if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_1 = True  #312 (line in Coconut source)
            if _coconut_match_check_1:  #312 (line in Coconut source)

                return withFailColor  #312 (line in Coconut source)



        if _coconut_match_check_1 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _color_of[A]:', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




if TYPE_CHECKING:  #315 (line in Coconut source)
    def _symbol(result: T.Any, unicode: bool) -> str:  #315 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Success, 'Success', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Success, 'Success', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #320 (line in Coconut source)
        _coconut_case_item_2 = result  #317 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Success, _coconut.typing.cast(Success, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #317 (line in Coconut source)
        if _coconut.isinstance(unicode, _coconut.bool) and unicode is True and _coconut.bool():  #317 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_2)  #317 (line in Coconut source)
            return "✔"  #317 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Success, _coconut.typing.cast(Success, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #318 (line in Coconut source)
        if _coconut.is_instance(result, _coconut_case_instance_3):  #318 (line in Coconut source)
            return "v"  #318 (line in Coconut source)
        _coconut_case_item_3 = result  #319 (line in Coconut source)
        if _coconut.isinstance(unicode, _coconut.bool) and unicode is True and _coconut.bool():  #319 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Pending)  #319 (line in Coconut source)
            return "‐"  #319 (line in Coconut source)
        if _coconut.isinstance(result, Pending):  #320 (line in Coconut source)
            return "-"  #320 (line in Coconut source)
        if _coconut.isinstance(unicode, _coconut.bool) and unicode is True:  #321 (line in Coconut source)
            return "✘"  #321 (line in Coconut source)
        return "x"  #322 (line in Coconut source)


else:  #315 (line in Coconut source)
    @_coconut_match_params('2 result, unicode', {"result": 'T.Any', "unicode": 'bool', "return": 'str'})  #315 (line in Coconut source)
    def _symbol(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #315 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #315 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #315 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #315 (line in Coconut source)
        if not _coconut_match_check_2:  #317 (line in Coconut source)
            if _coconut_match_args_len == 2:  #317 (line in Coconut source)
                if _coconut_match_args[1] is True:  #317 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #317 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Success):  #317 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Success, 'Success', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_match_check_2:  #317 (line in Coconut source)

                return "✔"  #317 (line in Coconut source)

        if not _coconut_match_check_2:  #318 (line in Coconut source)
            if _coconut_match_args_len == 2:  #318 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #318 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Success):  #318 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Success, 'Success', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #318 (line in Coconut source)
                        if not _coconut_match_kwargs:  #318 (line in Coconut source)
                            _coconut_match_check_2 = True  #318 (line in Coconut source)
            if _coconut_match_check_2:  #318 (line in Coconut source)

                return "v"  #318 (line in Coconut source)

        if not _coconut_match_check_2:  #319 (line in Coconut source)
            if _coconut_match_args_len == 2:  #319 (line in Coconut source)
                if _coconut_match_args[1] is True:  #319 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #319 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Pending):  #319 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #319 (line in Coconut source)
                            if not _coconut_match_kwargs:  #319 (line in Coconut source)
                                _coconut_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_match_check_2:  #319 (line in Coconut source)

                return "‐"  #319 (line in Coconut source)

        if not _coconut_match_check_2:  #320 (line in Coconut source)
            if _coconut_match_args_len == 2:  #320 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Pending):  #320 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Pending, 'Pending', 2)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_2 = True  #320 (line in Coconut source)
            if _coconut_match_check_2:  #320 (line in Coconut source)

                return "-"  #320 (line in Coconut source)

        if not _coconut_match_check_2:  #321 (line in Coconut source)
            if _coconut_match_args_len == 2:  #321 (line in Coconut source)
                if _coconut_match_args[1] is True:  #321 (line in Coconut source)
                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                        _coconut_match_check_2 = True  #321 (line in Coconut source)
            if _coconut_match_check_2:  #321 (line in Coconut source)

                return "✘"  #321 (line in Coconut source)

        if not _coconut_match_check_2:  #322 (line in Coconut source)
            if _coconut_match_args_len == 2:  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_2 = True  #322 (line in Coconut source)
            if _coconut_match_check_2:  #322 (line in Coconut source)

                return "x"  #322 (line in Coconut source)



        if _coconut_match_check_2 is False:  #315 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _symbol:', _coconut_match_args, _coconut_match_kwargs)  #315 (line in Coconut source)




@do  #325 (line in Coconut source)
async def _checks_item(path: Path, item: Item) -> FormatM[T.Any]:  #326 (line in Coconut source)
    unicode = await getConfigValue(((lambda _coconut_obj: _coconut_obj.outputUnicode) if TYPE_CHECKING else _coconut.operator.attrgetter("outputUnicode")))  #327 (line in Coconut source)
    times = await _times(item.itemDuration)  #328 (line in Coconut source)
    await write(f"{_indentation(path)}{path[1]} [")  #329 (line in Coconut source)
    await _color_of(item.itemResult)(write(_symbol(item.itemResult, unicode)))  #330 (line in Coconut source)
    await writeLine("]" + times)  #331 (line in Coconut source)
    await _indent_by(_indentation(path) + "  ", item.itemInfo)  #332 (line in Coconut source)
    return withPendingColor(_reason_pending(_indentation(path) + "  ", item.itemResult))  #333 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checks_item)  #325 (line in Coconut source)


@do  #336 (line in Coconut source)
async def _specdoc_item(path: Path, item: Item) -> FormatM[T.Any]:  #337 (line in Coconut source)
    n = await getFailCount  #338 (line in Coconut source)
    times = await _times(item.itemDuration)  #339 (line in Coconut source)
    failed = f" FAILED [{n}]" if (isinstance)(item.itemResult, Failure) else ""  #340 (line in Coconut source)
    return _color_of(item.itemResult)(  #341 (line in Coconut source)
        (seqM)(  #344 (line in Coconut source)
        (seqM)(  #343 (line in Coconut source)
        writeLine(f"{_indentation(path)}{path[1]}{failed}{times}"),  #342 (line in Coconut source)
        _indent_by(_indentation(path) + "  ", item.itemInfo)),  #343 (line in Coconut source)
        _reason_pending(_indentation(path) + "  ", item.itemResult)))  #344 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_specdoc_item)  #336 (line in Coconut source)


def formatRequirement(path: Path) -> str:  #348 (line in Coconut source)
    """
    formatRequirement :: Path -> String
    -- a path as a sentence: (("reverse",), "works") is "reverse works", and
    --  names without spaces are joined with dots
    """  #353 (line in Coconut source)
    _coconut_where_n_0 = next(  #355 (line in Coconut source)
        (i for i, group in enumerate(path[0]) if any(map(str.isspace, group))),  #356 (line in Coconut source)
        len(path[0]))  #357 (line in Coconut source)
    _coconut_where_groups_0 = ([".".join(path[0][:_coconut_where_n_0]),] if _coconut_where_n_0 else []) + list(path[0][_coconut_where_n_0:])  #359 (line in Coconut source)


    return (_coconut_where_groups_0[0] + " " if len(_coconut_where_groups_0) == 1 else "".join((group + ", " for group in _coconut_where_groups_0))) + path[1]  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatRequirement)  #348 (line in Coconut source)


def joinPath(path: Path) -> str:  #362 (line in Coconut source)
    """
    joinPath :: Path -> String
    """  #365 (line in Coconut source)
    return "/" + "/".join(path[0] + (path[1],)) + "/"  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinPath)  #362 (line in Coconut source)


def formatLocation(location: SrcLoc) -> str:  #369 (line in Coconut source)
    """
    formatLocation :: Location -> String
    """  #372 (line in Coconut source)
    return f"{location.srcLocFile}:{location.srcLocStartLine}: "  #373 (line in Coconut source)


#: what a line is split into to see what changed in it: escapes, words, and
#: single characters
if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatLocation)  #369 (line in Coconut source)


_chunk = _re.compile(  #378 (line in Coconut source)
    r"\\(?:\d+|ACK|CAN|DC[1-4]|DEL|DLE|ENQ|EOT|ESC|ETB|ETX|NAK|NUL|SOH|STX|SUB|SYN|EM|FS|GS|RS|SI|SO|US|[abfnrtv&'\"\\])"  #379 (line in Coconut source)
    + r"|[^\W_]+|.")  #380 (line in Coconut source)


def _line_changes(expected: str, actual: str) -> T.List[T.Any]:  #384 (line in Coconut source)
    return [  #385 (line in Coconut source)
        fmap("".join, d.__bimap__("".join, ident))  #386 (line in Coconut source)
        for d in getGroupedDiff(_chunk.findall(expected), _chunk.findall(actual))]  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_changes)  #384 (line in Coconut source)


if TYPE_CHECKING:  #391 (line in Coconut source)
    def _with_context(context: Maybe[int], first: bool, last: bool, lines: T.List[str]) -> T.List[FormatM[T.Any]]:  #391 (line in Coconut source)
        """
    Some lines that are the same in both, without those that are further than
    context from a difference (if that's three or more).
    """  #391 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        if _coconut.isinstance(context, Just):  #402 (line in Coconut source)
            n = _coconut.fields_of(Just)(context)[0]  #402 (line in Coconut source)
            if len(lines) - (0 if first else n) - (0 if last else n) >= 3:  #402 (line in Coconut source)
                _coconut_where_start_0 = 0 if first else n  #407 (line in Coconut source)
                _coconut_where_end_0 = len(lines) - (0 if last else n)  #408 (line in Coconut source)
                return ([write(line) for line in lines[:_coconut_where_start_0]]  #403 (line in Coconut source)
                    + [withInfoColor(write(f"@@ {_coconut_where_end_0 - _coconut_where_start_0} lines omitted @@")),]  #404 (line in Coconut source)
                    + [write(line) for line in lines[_coconut_where_end_0:]])  #405 (line in Coconut source)

        return [write(line) for line in lines]  #409 (line in Coconut source)


else:  #391 (line in Coconut source)
    @_coconut_match_params('1 context, first, last, lines', {"context": 'Maybe[int]', "first": 'bool', "last": 'bool', "lines": 'T.List[str]', "return": 'T.List[FormatM[T.Any]]'})  #391 (line in Coconut source)
    def _with_context(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)
        """
    Some lines that are the same in both, without those that are further than
    context from a difference (if that's three or more).
    """  #391 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #391 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #391 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #391 (line in Coconut source)
        if not _coconut_match_check_3:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("last" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("lines" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("first")  #402 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("last")  #402 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("lines")  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Just):  #402 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_20, Just, 'Just', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_21  #402 (line in Coconut source)
                    _coconut_match_set_name_last = _coconut_match_temp_22  #402 (line in Coconut source)
                    _coconut_match_set_name_lines = _coconut_match_temp_23  #402 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #402 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_24[0]  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_3 = True  #402 (line in Coconut source)
            if _coconut_match_check_3:  #402 (line in Coconut source)
                n = _coconut_match_set_name_n  #402 (line in Coconut source)
                first = _coconut_match_set_name_first  #402 (line in Coconut source)
                last = _coconut_match_set_name_last  #402 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #402 (line in Coconut source)
                if len(lines) - (0 if first else n) - (0 if last else n) >= 3:  #402 (line in Coconut source)

                    _coconut_where_start_0 = 0 if first else n  #407 (line in Coconut source)
                    _coconut_where_end_0 = len(lines) - (0 if last else n)  #408 (line in Coconut source)
                    return ([write(line) for line in lines[:_coconut_where_start_0]]  #403 (line in Coconut source)
                        + [withInfoColor(write(f"@@ {_coconut_where_end_0 - _coconut_where_start_0} lines omitted @@")),]  #404 (line in Coconut source)
                        + [write(line) for line in lines[_coconut_where_end_0:]])  #405 (line in Coconut source)

                else:  #402 (line in Coconut source)
                    _coconut_match_check_3 = False  #402 (line in Coconut source)

        if not _coconut_match_check_3:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("lines" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("lines")  #409 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_match_temp_25  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_3 = True  #409 (line in Coconut source)
            if _coconut_match_check_3:  #409 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #409 (line in Coconut source)

                return [write(line) for line in lines]  #409 (line in Coconut source)



        if _coconut_match_check_3 is False:  #391 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_context:', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)




def _diff_lines(context: Maybe[int], expected: str, actual: str) -> (_coconut.typing.Tuple[T.List[FormatM[T.Any]], T.List[FormatM[T.Any]]]):  #412 (line in Coconut source)
    """How to write each line of what's expected, and of what there was."""  #413 (line in Coconut source)
    runs = getGroupedDiff(expected.split("\n"), actual.split("\n"))  #414 (line in Coconut source)
# (a line that changed is shown with only what changed in it colored)
    changed = {  #416 (line in Coconut source)
        i: _line_changes(run.first[0], after.second[0])  #417 (line in Coconut source)
        for i, (run, after) in enumerate(zip(runs, runs[1:]))  #418 (line in Coconut source)
        if (isinstance)(run, First) and (isinstance)(after, Second) and len(  #419 (line in Coconut source)
            run.first  #420 (line in Coconut source)
        ) == len(after.second) == 1}  #421 (line in Coconut source)

    @_coconut_tco  #424 (line in Coconut source)
    def side(  #424 (line in Coconut source)
        i: int,  #425 (line in Coconut source)
        run: T.Any,  #426 (line in Coconut source)
        wanted: type,  #427 (line in Coconut source)
        chunk: _coconut.typing.Callable[[str], FormatM[Unit]]  #428 (line in Coconut source)
        ) -> T.List[FormatM[T.Any]]:  #429 (line in Coconut source)
        _coconut_case_match_to_0 = run  #430 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #431 (line in Coconut source)
            _coconut_match_set_name_lines = _coconut_sentinel  #431 (line in Coconut source)
            lines = _coconut_sentinel  #431 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Both):  #431 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_0, Both, 'Both', 2)  # type: _coconut_matched_fields  #431 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #431 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_match_temp_26[0]  #431 (line in Coconut source)
                _coconut_case_match_check_0 = True  #431 (line in Coconut source)
        if _coconut_case_match_check_0:  #431 (line in Coconut source)
            lines = _coconut_match_set_name_lines  #431 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #431 (line in Coconut source)
            return _coconut_tail_call_of(_with_context)(context, i == 0, i == len(runs) - 1, lines)  #432 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #433 (line in Coconut source)
                try: assert not _coconut.isinstance(run, _coconut.unhandled_data_type(Both, 2)[0] or Both)  #433 (line in Coconut source)
                finally: pass  #433 (line in Coconut source)
            _coconut_case_match_check_0 = True  #433 (line in Coconut source)
            if _coconut_case_match_check_0 and not (not (isinstance)(run, wanted)):  #433 (line in Coconut source)
                _coconut_case_match_check_0 = False  #433 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #433 (line in Coconut source)
                if TYPE_CHECKING:  #433 (line in Coconut source)
                    assert not (isinstance)(run, wanted)  #433 (line in Coconut source)
                return []  #434 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #435 (line in Coconut source)
            changes = changed.get(i if wanted is First else i - 1)  #436 (line in Coconut source)
            return [chunk(line) for line in run[0]] if changes is None else [  #437 (line in Coconut source)
                (asTypeOf)(  #440 (line in Coconut source)
                mapM_(lambda d: write(d[0]) if (isinstance)(d, Both) else chunk(d[0]), [  #438 (line in Coconut source)
                    d for d in changes if (isinstance)(d, (Both, wanted))]),  #439 (line in Coconut source)
                _none),]  #440 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(side, None,  #424 (line in Coconut source)
        lambda: {"int": lambda: int,  #425 (line in Coconut source)
        "T": lambda: T,  #426 (line in Coconut source)
        "type": lambda: type,  #427 (line in Coconut source)
        "_coconut": lambda: _coconut, "str": lambda: str, "FormatM": lambda: FormatM, "Unit": lambda: Unit})  #428 (line in Coconut source)


    return (  #443 (line in Coconut source)
        [line for i, run in enumerate(runs) for line in side(i, run, First, extraChunk)], [  #444 (line in Coconut source)
            line  #446 (line in Coconut source)
            for i, run in enumerate(runs)  #447 (line in Coconut source)
            for line in side(i, run, Second, missingChunk)])  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_diff_lines)  #412 (line in Coconut source)


_margin = " " * 7  #453 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _write_side(label: str, lines: T.List[FormatM[T.Any]]) -> FormatM[T.Any]:  #456 (line in Coconut source)
    if TYPE_CHECKING:  #457 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((seqM)((seqM)(write("" if i == 0 else _margin + " " * len(label)), line), write("\n"))) for [i, line] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #458 (line in Coconut source)
    else:  #457 (line in Coconut source)
        @_coconut_tco  #457 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #457 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)
            _coconut_match_check_4 = False  #457 (line in Coconut source)
            if TYPE_CHECKING:  #457 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_sentinel  #457 (line in Coconut source)
                i = _coconut_sentinel  #457 (line in Coconut source)
                line = _coconut_sentinel  #457 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #458 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
            if _coconut_match_args_len == 1:  #457 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #457 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_27) == 2):  #457 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_27[0]  #457 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_27[1]  #457 (line in Coconut source)
                    if not _coconut_match_kwargs:  #457 (line in Coconut source)
                        _coconut_match_check_4 = True  #457 (line in Coconut source)
            if _coconut_match_check_4:  #457 (line in Coconut source)
                i = _coconut_match_set_name_i  #457 (line in Coconut source)
                line = _coconut_match_set_name_line  #457 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #457 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((i, line)) => write("" if i == 0 else _margin + " " * len(label)) `seqM` line `seqM` write("\\n")),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #457 (line in Coconut source)
            if _coconut_match_check_4 is False:  #457 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((i, line)) => write("" if i == 0 else _margin + " " * len(label)) `seqM` line `seqM` write("\\n")),', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)
            return _coconut_tail_call_of((seqM))((seqM)(write("" if i == 0 else _margin + " " * len(label)), line), write("\n"))  #458 (line in Coconut source)

    return _coconut_tail_call_of((asTypeOf))(  #460 (line in Coconut source)
        (seqM)(withFailColor(write(_margin + label)), mapM_(  #457 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((seqM)((seqM)(write("" if i == 0 else _margin + " " * len(label)), line), write("\n"))) for [i, line] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #458 (line in Coconut source)
        list(enumerate(lines)))),  #459 (line in Coconut source)
        _none)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_side)  #456 (line in Coconut source)


if TYPE_CHECKING:  #463 (line in Coconut source)
    @_coconut_tco  #463 (line in Coconut source)
    def _write_reason(reason: FailureReason) -> FormatM[T.Any]:  #463 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #463 (line in Coconut source)
            if _coconut.isinstance(reason, _coconut.unhandled_data_type(NoReason, 0)[0] or NoReason) or _coconut.isinstance(reason, _coconut.unhandled_data_type(Reason, 1)[0] or Reason) or _coconut.isinstance(reason, _coconut.unhandled_data_type(ExpectedButGot, 3)[0] or ExpectedButGot) or _coconut.isinstance(reason, _coconut.unhandled_data_type(Error, 2)[0] or Error):  #463 (line in Coconut source)
                pass  #463 (line in Coconut source)
            else:  #463 (line in Coconut source)
                _coconut.match_must_be_total(reason)  #463 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, NoReason, 'NoReason', 0)  # type: _coconut_matched_fields  #465 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Reason, 'Reason', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, ExpectedButGot, 'ExpectedButGot', 3)  # type: _coconut_matched_fields  #467 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Error, 'Error', 2)  # type: _coconut_matched_fields  #470 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(NoReason, _coconut.typing.cast(NoReason, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #465 (line in Coconut source)
        if _coconut.is_instance(reason, _coconut_case_instance_4):  #465 (line in Coconut source)
            return _none  #465 (line in Coconut source)
        if _coconut.isinstance(reason, Reason):  #466 (line in Coconut source)
            msg = _coconut.fields_of(Reason)(reason)[0]  #466 (line in Coconut source)
            return withFailColor(_indent_by(_margin, msg))  #466 (line in Coconut source)
        if _coconut.isinstance(reason, ExpectedButGot):  #467 (line in Coconut source)
            preface = _coconut.fields_of(ExpectedButGot)(reason)[0]  #467 (line in Coconut source)
            expected = _coconut.fields_of(ExpectedButGot)(reason)[1]  #467 (line in Coconut source)
            actual = _coconut.fields_of(ExpectedButGot)(reason)[2]  #467 (line in Coconut source)
            return _write_difference(  #467 (line in Coconut source)
                preface, expected, actual)  #468 (line in Coconut source)
        if _coconut.isinstance(reason, Error):  #470 (line in Coconut source)
            info = _coconut.fields_of(Error)(reason)[0]  #470 (line in Coconut source)
            exc = _coconut.fields_of(Error)(reason)[1]  #470 (line in Coconut source)
            return ((seqM)(  #472 (line in Coconut source)
                (asTypeOf)(mapM_(_coconut_partial(_indent_by, _margin), info), _none),  #471 (line in Coconut source)
                withFailColor(  #472 (line in Coconut source)
                    _indent_by(_margin, "uncaught exception: " + formatException(exc)))))  #473 (line in Coconut source)


        raise _coconut.NotImplementedError  #463 (line in Coconut source)
else:  #463 (line in Coconut source)
    @_coconut_tco  #463 (line in Coconut source)
    @_coconut_match_params('1 reason', {"reason": 'FailureReason', "return": 'FormatM[T.Any]'})  #464 (line in Coconut source)
    def _write_reason(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #463 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #463 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #463 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #463 (line in Coconut source)
        if not _coconut_match_check_5:  #465 (line in Coconut source)
            if _coconut_match_args_len == 1:  #465 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #465 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, NoReason):  #465 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, NoReason, 'NoReason', 0)  # type: _coconut_matched_fields  #465 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #465 (line in Coconut source)
                            _coconut_match_check_5 = True  #465 (line in Coconut source)
            if _coconut_match_check_5:  #465 (line in Coconut source)

                return _none  #465 (line in Coconut source)

        if not _coconut_match_check_5:  #466 (line in Coconut source)
            if _coconut_match_args_len == 1:  #466 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Reason):  #466 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Reason, 'Reason', 1)  # type: _coconut_matched_fields  #466 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #466 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_31[0]  #466 (line in Coconut source)
                        if not _coconut_match_kwargs:  #466 (line in Coconut source)
                            _coconut_match_check_5 = True  #466 (line in Coconut source)
            if _coconut_match_check_5:  #466 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #466 (line in Coconut source)

                return _coconut_tail_call_of(withFailColor)(_indent_by(_margin, msg))  #466 (line in Coconut source)

        if not _coconut_match_check_5:  #467 (line in Coconut source)
            if _coconut_match_args_len == 1:  #467 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #467 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, ExpectedButGot):  #467 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, ExpectedButGot, 'ExpectedButGot', 3)  # type: _coconut_matched_fields  #467 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #467 (line in Coconut source)
                        _coconut_match_set_name_preface = _coconut_match_temp_33[0]  #467 (line in Coconut source)
                        _coconut_match_set_name_expected = _coconut_match_temp_33[1]  #467 (line in Coconut source)
                        _coconut_match_set_name_actual = _coconut_match_temp_33[2]  #467 (line in Coconut source)
                        if not _coconut_match_kwargs:  #467 (line in Coconut source)
                            _coconut_match_check_5 = True  #467 (line in Coconut source)
            if _coconut_match_check_5:  #467 (line in Coconut source)
                preface = _coconut_match_set_name_preface  #467 (line in Coconut source)
                expected = _coconut_match_set_name_expected  #467 (line in Coconut source)
                actual = _coconut_match_set_name_actual  #467 (line in Coconut source)

                return _coconut_tail_call_of(_write_difference)(  #467 (line in Coconut source)
                    preface, expected, actual)  #468 (line in Coconut source)

        if not _coconut_match_check_5:  #470 (line in Coconut source)
            if _coconut_match_args_len == 1:  #470 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #470 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Error):  #470 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Error, 'Error', 2)  # type: _coconut_matched_fields  #470 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #470 (line in Coconut source)
                        _coconut_match_set_name_info = _coconut_match_temp_35[0]  #470 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_35[1]  #470 (line in Coconut source)
                        if not _coconut_match_kwargs:  #470 (line in Coconut source)
                            _coconut_match_check_5 = True  #470 (line in Coconut source)
            if _coconut_match_check_5:  #470 (line in Coconut source)
                info = _coconut_match_set_name_info  #470 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #470 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(  #472 (line in Coconut source)
                    (asTypeOf)(mapM_(_coconut_partial(_indent_by, _margin), info), _none),  #471 (line in Coconut source)
                    withFailColor(  #472 (line in Coconut source)
                        _indent_by(_margin, "uncaught exception: " + formatException(exc))))  #473 (line in Coconut source)



        if _coconut_match_check_5 is False:  #463 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_reason:', _coconut_match_args, _coconut_match_kwargs)  #463 (line in Coconut source)




@do  #478 (line in Coconut source)
async def _write_difference(  #479 (line in Coconut source)
    preface: Maybe[str],  #480 (line in Coconut source)
    expected: str,  #481 (line in Coconut source)
    actual: str  #482 (line in Coconut source)
    ) -> FormatM[T.Any]:  #483 (line in Coconut source)
    config = await getConfigValue(ident)  #484 (line in Coconut source)
# (without a diff, everything is the same color as if nothing had changed)
    expected_lines, actual_lines = _diff_lines(config.diffContext, expected, actual) if config.useDiff else (  #486 (line in Coconut source)
        list(map(write, expected.split("\n"))), list(map(write, actual.split("\n"))))  #487 (line in Coconut source)
    await ((asTypeOf)(mapM_(_coconut_partial(_indent_by, _margin), preface), _none))  #489 (line in Coconut source)
    await _write_side("expected: ", expected_lines)  #490 (line in Coconut source)
    return _write_side(" but got: ", actual_lines)  #491 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_difference)  #478 (line in Coconut source)


@do  #494 (line in Coconut source)
async def _write_failure(n: int, record: FailureRecord) -> FormatM[T.Any]:  #495 (line in Coconut source)
    config = await getConfigValue(ident)  #496 (line in Coconut source)
    await (  #497 (line in Coconut source)
        (asTypeOf)(  #500 (line in Coconut source)
        mapM_(  #497 (line in Coconut source)
        lambda location: withInfoColor(writeLine("  " + formatLocation(location))),  #498 (line in Coconut source)
        record.failureRecordLocation),  #499 (line in Coconut source)
        _none))  #500 (line in Coconut source)
    await writeLine(f"  {n}) {formatRequirement(record.failureRecordPath)}")  #501 (line in Coconut source)
    await _write_reason(record.failureRecordMessage)  #502 (line in Coconut source)
    return writeLine("") if config.expertMode else (  #503 (line in Coconut source)
        writeLine(  #504 (line in Coconut source)
            f"\n  To rerun use: --match \"{joinPath(record.failureRecordPath)}\" --seed {config.usedSeed}\n"))  #505 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_failure)  #494 (line in Coconut source)


@do  #510 (line in Coconut source)
async def _failed_formatter() -> FormatM[T.Any]:  #511 (line in Coconut source)
    failures = await getFailMessages  #512 (line in Coconut source)
    seed = await getConfigValue(((lambda _coconut_obj: _coconut_obj.usedSeed) if TYPE_CHECKING else _coconut.operator.attrgetter("usedSeed")))  #513 (line in Coconut source)
    await writeLine("")  #514 (line in Coconut source)
    if TYPE_CHECKING:  #515 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_write_failure(n, record)) for [n, record] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #517 (line in Coconut source)
    else:  #515 (line in Coconut source)
        @_coconut_tco  #515 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #515 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #515 (line in Coconut source)
            _coconut_match_check_6 = False  #515 (line in Coconut source)
            if TYPE_CHECKING:  #515 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #515 (line in Coconut source)
                _coconut_match_set_name_record = _coconut_sentinel  #515 (line in Coconut source)
                n = _coconut_sentinel  #515 (line in Coconut source)
                record = _coconut_sentinel  #515 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #515 (line in Coconut source)
            if _coconut_match_args_len == 1:  #515 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #515 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2):  #515 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_36[0]  #515 (line in Coconut source)
                    _coconut_match_set_name_record = _coconut_match_temp_36[1]  #515 (line in Coconut source)
                    if not _coconut_match_kwargs:  #515 (line in Coconut source)
                        _coconut_match_check_6 = True  #515 (line in Coconut source)
            if _coconut_match_check_6:  #515 (line in Coconut source)
                n = _coconut_match_set_name_n  #515 (line in Coconut source)
                record = _coconut_match_set_name_record  #515 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #515 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'`seqM` mapM_((def ((n, record)) => _write_failure(n, record)), list(enumerate(failures, 1)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #515 (line in Coconut source)
            if _coconut_match_check_6 is False:  #515 (line in Coconut source)
                raise _coconut_FunctionMatchError('`seqM` mapM_((def ((n, record)) => _write_failure(n, record)), list(enumerate(failures, 1)))', _coconut_match_args, _coconut_match_kwargs)  #515 (line in Coconut source)
            return _coconut_tail_call_of(_write_failure)(n, record)  #517 (line in Coconut source)

    return _none if not failures else (  #515 (line in Coconut source)
        (seqM)(  #518 (line in Coconut source)
        (seqM)(  #517 (line in Coconut source)
        writeLine("Failures:\n"),  #516 (line in Coconut source)
        mapM_((((lambda _coconut_lambda_arg_0: ([(_write_failure(n, record)) for [n, record] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(enumerate(failures, 1)))),  #517 (line in Coconut source)
        writeLine(f"Randomized with seed {seed}\n")))  #518 (line in Coconut source)


#: defaultFailedFormatter :: FormatM ()
#: -- says what failed, and why

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed_formatter)  #510 (line in Coconut source)


defaultFailedFormatter = _failed_formatter()  #524 (line in Coconut source)


@do  #527 (line in Coconut source)
async def _footer() -> FormatM[T.Any]:  #528 (line in Coconut source)
    seconds = await getRealTime  #529 (line in Coconut source)
    cpu_seconds = await getCPUTime  #530 (line in Coconut source)
    fails = await getFailCount  #531 (line in Coconut source)
    pendings = await getPendingCount  #532 (line in Coconut source)
    total = await getTotalCount  #533 (line in Coconut source)
    cpu = "".join((f", used {s:.4f} seconds of CPU time" for s in cpu_seconds))  #534 (line in Coconut source)
    await writeLine(f"Finished in {seconds:.4f} seconds{cpu}")  #535 (line in Coconut source)
    color = (  #536 (line in Coconut source)
        withFailColor if fails else withPendingColor if pendings else withSuccessColor)  #537 (line in Coconut source)
    waiting = f", {pendings} pending" if pendings else ""  #539 (line in Coconut source)
    return color(  #540 (line in Coconut source)
        writeLine(f"{_plural(total, 'example')}, {_plural(fails, 'failure')}{waiting}"))  #541 (line in Coconut source)


#: defaultFooter :: FormatM ()
#: -- says how long it took, and how many examples there were

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_footer)  #527 (line in Coconut source)


defaultFooter = _footer()  #547 (line in Coconut source)


#: failed_examples :: Formatter
failed_examples = silent._replace(  #551 (line in Coconut source)
    formatterDone=(seqM)(defaultFailedFormatter, defaultFooter))  #552 (line in Coconut source)


#: progress :: Formatter
progress = failed_examples._replace(formatterItemDone=lambda _, item: (  #557 (line in Coconut source)
    _color_of(item.itemResult)(  #558 (line in Coconut source)
        write("F" if (isinstance)(item.itemResult, Failure) else "."))))  #559 (line in Coconut source)


#: specdoc :: Formatter
specdoc = failed_examples._replace(  #565 (line in Coconut source)
    formatterStarted=writeLine(""),  #566 (line in Coconut source)
    formatterGroupStarted=lambda path: writeLine(_indentation(path) + path[1]),  #567 (line in Coconut source)
    formatterItemDone=_specdoc_item)  #568 (line in Coconut source)


#: checks :: Formatter
checks = specdoc._replace(  #573 (line in Coconut source)
    formatterItemStarted=lambda path: writeTransient(f"{_indentation(path)}{path[1]} [ ]"),  #574 (line in Coconut source)
    formatterItemDone=_checks_item)  #575 (line in Coconut source)


__all__ = [  #579 (line in Coconut source)
    "Path",  #580 (line in Coconut source)
    "checks",  #581 (line in Coconut source)
    "Item",  #582 (line in Coconut source)
    "FailureRecord",  #583 (line in Coconut source)
    "FormatConfig",  #584 (line in Coconut source)
    "FormatM",  #585 (line in Coconut source)
    "getConfigValue",  #586 (line in Coconut source)
    "write",  #587 (line in Coconut source)
    "writeLine",  #588 (line in Coconut source)
    "writeTransient",  #589 (line in Coconut source)
    "withInfoColor",  #590 (line in Coconut source)
    "withSuccessColor",  #591 (line in Coconut source)
    "withPendingColor",  #592 (line in Coconut source)
    "withFailColor",  #593 (line in Coconut source)
    "extraChunk",  #594 (line in Coconut source)
    "missingChunk",  #595 (line in Coconut source)
    "getSuccessCount",  #596 (line in Coconut source)
    "getPendingCount",  #597 (line in Coconut source)
    "getFailCount",  #598 (line in Coconut source)
    "getTotalCount",  #599 (line in Coconut source)
    "getExpectedTotalCount",  #600 (line in Coconut source)
    "getRealTime",  #601 (line in Coconut source)
    "getCPUTime",  #602 (line in Coconut source)
    "getFailMessages",  #603 (line in Coconut source)
    "Formatter",  #604 (line in Coconut source)
    "silent",  #605 (line in Coconut source)
    "formatRequirement",  #606 (line in Coconut source)
    "joinPath",  #607 (line in Coconut source)
    "formatLocation",  #608 (line in Coconut source)
    "formatException",  #609 (line in Coconut source)
    "defaultFailedFormatter",  #610 (line in Coconut source)
    "defaultFooter",  #611 (line in Coconut source)
    "failed_examples",  #612 (line in Coconut source)
    "progress",  #613 (line in Coconut source)
    "specdoc"]  #614 (line in Coconut source)
